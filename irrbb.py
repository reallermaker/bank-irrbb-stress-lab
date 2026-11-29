"""Interest-rate risk for a stylized USD banking book. Money is in USD millions."""

from dataclasses import dataclass, replace
from pathlib import Path
from typing import Literal

import numpy as np
import pandas as pd


BP = 1e-4
USD_PARALLEL_BP = 200
USD_SHORT_BP = 300
USD_LONG_BP = 225
SCENARIOS = (
    "Parallel up", "Parallel down", "Steepener", "Flattener", "Short up", "Short down"
)
CORE_RUNOFF_MULTIPLIERS = np.array([0.50, 0.75, 1.00, 1.25, 1.50])


@dataclass(frozen=True)
class Position:
    name: str
    balance: float
    annual_rate: float
    repricing_month: int
    kind: Literal["fixed", "floating", "nmd"] = "fixed"


def example_book(cash_rate, treasury_rate):
    """Negative balances represent funding. Repricing month 0 marks an NMD."""
    return (
        Position("Fixed-rate loans", 50, 0.0610, 72),
        Position("Floating-rate loans", 40, 0.0615, 3, "floating"),
        Position("7-year Treasuries", 20, treasury_rate, 84),
        Position("1-month cash placements", 10, cash_rate, 1, "floating"),
        Position("Non-maturity deposits", -80, 0.0180, 0, "nmd"),
        Position("6-month time deposits", -20, 0.0425, 6),
        Position("2-year wholesale funding", -10, 0.0485, 24),
    )


def shorten_treasuries(book, amount):
    """Redeploy Treasury face value into cash placements at par."""
    treasury, cash = 2, 3  # The two positions in example_book.
    if not 0 <= amount <= book[treasury].balance:
        raise ValueError("Reallocation must be within the Treasury balance.")
    shorter = list(book)
    shorter[treasury] = replace(book[treasury], balance=book[treasury].balance - amount)
    shorter[cash] = replace(book[cash], balance=book[cash].balance + amount)
    return tuple(shorter)


def load_treasury_curve(path: str | Path):
    data = pd.read_csv(path)
    required = {1, 3, 6, 12, 84, 120}
    if (
        data["as_of"].isna().any()
        or data["as_of"].nunique() != 1
        or data["tenor_months"].duplicated().any()
        or not required.issubset(data["tenor_months"])
        or not np.isfinite(data["par_yield_pct"]).all()
        or not data["tenor_months"].between(1, 120).all()
        or not data["tenor_months"].mod(1).eq(0).all()
    ):
        raise ValueError("Expected one dated, complete Treasury curve with unique monthly tenors.")
    as_of = pd.to_datetime(data["as_of"].iat[0], format="%Y-%m-%d").date()
    return as_of, data.set_index("tenor_months")["par_yield_pct"].sort_index() / 100


def bootstrap_discount_curve(par_yields):
    """Return log discount factors, with semiannual par-coupon bootstrapping."""
    coupon_months = np.arange(6, 121, 6)
    coupon_rates = np.interp(coupon_months, par_yields.index, par_yields) / 2
    discounts = []
    for coupon in coupon_rates:
        discounts.append((1 - coupon * sum(discounts)) / (1 + coupon))

    front_months = par_yields.index[par_yields.index < 6].to_numpy()
    front_par = par_yields.loc[front_months].to_numpy()
    front_log_df = -(front_months / 6) * np.log1p(front_par / 2)
    if np.any(np.asarray(discounts) <= 0) or not np.isfinite(front_log_df).all():
        raise ValueError("Yield inputs produced invalid discount factors.")
    return pd.Series(
        np.r_[0.0, front_log_df, np.log(discounts)],
        index=np.r_[0, front_months, coupon_months],
        name="log_discount_factor",
    )


def usd_shocks(years):
    """BCBS SRP31.90–31.92 (effective 2026-01-01), in basis points."""
    years = np.asarray(years, dtype=float)
    short_weight = np.exp(-years / 4)
    short = USD_SHORT_BP * short_weight
    long = USD_LONG_BP * (1 - short_weight)
    return pd.DataFrame(
        {
            "Parallel up": np.full(years.shape, USD_PARALLEL_BP),
            "Parallel down": np.full(years.shape, -USD_PARALLEL_BP),
            "Steepener": -0.65 * short + 0.90 * long,
            "Flattener": 0.80 * short - 0.60 * long,
            "Short up": short,
            "Short down": -short,
        },
        index=years,
    )


def repricing_cashflows(book, core_share=0.70, core_life_months=36):
    """Preserve each tranche's signed principal and accrue coupon to repricing."""
    if not 0 <= core_share <= 1 or not 12 <= core_life_months <= 80:
        raise ValueError("Core share must be 0–1 and average core life 12–80 months.")

    rows = []
    for position in book:
        if position.kind == "nmd":
            core_months = core_life_months * CORE_RUNOFF_MULTIPLIERS
            tranches = [(1, 1 - core_share)]
            tranches.extend((month, core_share / len(core_months)) for month in core_months)
        else:
            tranches = [(position.repricing_month, 1.0)]

        for end_month, share in tranches:
            months = np.r_[np.arange(6, end_month, 6), end_month]
            accrual_years = np.diff(np.r_[0, months]) / 12
            amount = position.balance * share
            principal = np.zeros(len(months))
            principal[-1] = amount
            interest = amount * position.annual_rate * accrual_years
            rows.extend(zip([position.name] * len(months), months, principal, interest))

    return pd.DataFrame(rows, columns=["position", "month", "principal", "interest"])


def eve_by_position(cashflows, log_discount_curve):
    """Reprice signed cash flows using scenario-specific discount factors."""
    months = cashflows["month"].to_numpy()
    if not cashflows["month"].between(0, log_discount_curve.index.max()).all():
        raise ValueError("Cash-flow dates must be within the discount curve.")
    base_log_df = np.interp(months, log_discount_curve.index, log_discount_curve)
    years = months / 12
    shocked_log_df = base_log_df[:, None] - years[:, None] * BP * usd_shocks(years)
    all_log_df = shocked_log_df.assign(Base=base_log_df)[["Base", *SCENARIOS]]
    discounted = np.exp(all_log_df).mul(
        (cashflows["principal"] + cashflows["interest"]).to_numpy(), axis=0
    )
    return discounted.groupby(cashflows["position"].to_numpy(), sort=False).sum()


def project_nii(book, parallel_shock_bp=0, deposit_beta=0.30):
    """One-year static-balance accrual, with like-for-like maturities replaced."""
    if not 0 <= deposit_beta <= 1:
        raise ValueError("Deposit beta must be between 0 and 1.")
    months = np.arange(1, 13)
    shock = parallel_shock_bp * BP
    accruals = {}
    for position in book:
        if position.kind == "nmd":
            new_rate = max(position.annual_rate + deposit_beta * shock, 0.0)
            reset_month = 1  # Administered rate takes effect at the start of month 2.
        else:
            new_rate = position.annual_rate + shock
            reset_month = position.repricing_month
        rate = np.where(months > reset_month, new_rate, position.annual_rate)
        accruals[position.name] = position.balance * rate / 12
    return pd.DataFrame(accruals, index=pd.Index(months, name="month"))
