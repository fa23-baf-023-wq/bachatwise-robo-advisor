"""
BachatWise — Shariah-Compliant Robo-Advisory Prototype (Assignment 4)
Course: Financial Innovation and Technology
Primary Fintech Model: Robo-Advisory and Wealth Tech

Educational prototype demonstrating algorithmic Shariah risk profiling,
halal asset allocation, compound wealth projection, ±5% drift rebalancing,
dividend purification & Zakat estimation, and platform revenue unit economics.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# ---------------------------------------------------------------------------
# Page Configuration & Styling
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="BachatWise | Shariah Robo-Advisor Prototype",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Palette aligned with Assignment 3 report (Classic Navy, Steel Blue, Emerald)
NAVY = "#1B365D"
STEEL = "#4A6FA5"
SLATE_LIGHT = "#CBD5E1"
EMERALD = "#15803D"

# ---------------------------------------------------------------------------
# Core Model Constants (Consistent with Assignment 3 Report)
# ---------------------------------------------------------------------------
# Illustrative expected annual nominal returns and volatilities for Pakistan
ASSET_ASSUMPTIONS = {
    "Islamic Money Market Funds": {"expected_return": 0.120, "volatility": 0.015, "dividend_yield": 0.000},
    "Govt. Ijarah Sukuk":         {"expected_return": 0.130, "volatility": 0.035, "dividend_yield": 0.000},
    "KMI-30 Shariah Equity ETFs": {"expected_return": 0.180, "volatility": 0.200, "dividend_yield": 0.065},
}

# Five Shariah-screened model portfolios (exact weights from Assignment 3, Fig. 1)
MODEL_PORTFOLIOS = {
    "Conservative": {
        "score_range": (1, 20),
        "weights": {"Islamic Money Market Funds": 0.85, "Govt. Ijarah Sukuk": 0.15, "KMI-30 Shariah Equity ETFs": 0.00},
        "summary": "Capital preservation focus for short-term emergency funds (under 2 years).",
    },
    "Moderately Conservative": {
        "score_range": (21, 40),
        "weights": {"Islamic Money Market Funds": 0.60, "Govt. Ijarah Sukuk": 0.25, "KMI-30 Shariah Equity ETFs": 0.15},
        "summary": "Steady halal income with mild Shariah equity exposure to outpace inflation.",
    },
    "Balanced": {
        "score_range": (41, 60),
        "weights": {"Islamic Money Market Funds": 0.40, "Govt. Ijarah Sukuk": 0.30, "KMI-30 Shariah Equity ETFs": 0.30},
        "summary": "Balanced mix of liquidity, sovereign Sukuk stability, and PSX KMI-30 growth.",
    },
    "Growth": {
        "score_range": (61, 80),
        "weights": {"Islamic Money Market Funds": 0.25, "Govt. Ijarah Sukuk": 0.25, "KMI-30 Shariah Equity ETFs": 0.50},
        "summary": "Growth-oriented halal allocation for medium-to-long-term goals (5+ years).",
    },
    "Aggressive Growth": {
        "score_range": (81, 100),
        "weights": {"Islamic Money Market Funds": 0.15, "Govt. Ijarah Sukuk": 0.20, "KMI-30 Shariah Equity ETFs": 0.65},
        "summary": "Maximum long-term compounding through Shariah-screened KMI-30 equity ETFs.",
    },
}

ADVISORY_FEE_RATE = 0.0075   # 0.75% annual AUM fee (zero front-end load)
DRIFT_THRESHOLD = 0.05       # ±5 percentage points triggers automated rebalancing
PURIFICATION_RATIO = 0.015   # Illustrative 1.5% charity purification on equity dividends (<5% SECP cap)
ZAKAT_RATE = 0.025           # 2.5% annual Zakat rate


# ---------------------------------------------------------------------------
# Financial Calculation Functions
# ---------------------------------------------------------------------------
def compute_risk_score(age: int, horizon_years: int, income_stability: str, drawdown_reaction: str, knowledge_level: str) -> int:
    """Compute a deterministic risk score (1-100) from user profile responses."""
    if age <= 24:
        age_pts = 20
    elif age <= 30:
        age_pts = 16
    elif age <= 40:
        age_pts = 11
    else:
        age_pts = 6

    if horizon_years >= 8:
        horizon_pts = 30
    elif horizon_years >= 5:
        horizon_pts = 24
    elif horizon_years >= 3:
        horizon_pts = 16
    elif horizon_years >= 2:
        horizon_pts = 10
    else:
        horizon_pts = 4

    stability_map = {
        "Salaried (Fixed Monthly Income)": 15,
        "Freelancer (Variable Remittances)": 10,
        "University Student (Part-Time / Allowance)": 7,
    }
    stability_pts = stability_map.get(income_stability, 10)

    drawdown_map = {
        "Withdraw everything immediately to avoid losses": 3,
        "Pause deposits and wait until the market recovers": 12,
        "Stay invested and continue regular Raast deposits": 20,
        "Invest extra cash to buy KMI-30 ETFs at lower prices": 25,
    }
    drawdown_pts = drawdown_map.get(drawdown_reaction, 12)

    knowledge_map = {
        "Beginner (First-time investor)": 4,
        "Intermediate (Know mutual funds / Sukuk)": 7,
        "Experienced (Familiar with PSX / ETFs)": 10,
    }
    knowledge_pts = knowledge_map.get(knowledge_level, 4)

    total_score = age_pts + horizon_pts + stability_pts + drawdown_pts + knowledge_pts
    return int(np.clip(total_score, 1, 100))


def select_portfolio(risk_score: int) -> tuple:
    """Map a risk score (1-100) to one of the five BachatWise Shariah portfolios."""
    for name, cfg in MODEL_PORTFOLIOS.items():
        low, high = cfg["score_range"]
        if low <= risk_score <= high:
            return name, cfg
    return "Balanced", MODEL_PORTFOLIOS["Balanced"]


def portfolio_expected_metrics(weights: dict) -> tuple:
    """Calculate weighted expected annual return (gross) and approximate portfolio volatility."""
    gross_return = sum(weights[a] * ASSET_ASSUMPTIONS[a]["expected_return"] for a in weights)
    w_mm = weights["Islamic Money Market Funds"]
    w_sk = weights["Govt. Ijarah Sukuk"]
    w_eq = weights["KMI-30 Shariah Equity ETFs"]
    v_mm = ASSET_ASSUMPTIONS["Islamic Money Market Funds"]["volatility"]
    v_sk = ASSET_ASSUMPTIONS["Govt. Ijarah Sukuk"]["volatility"]
    v_eq = ASSET_ASSUMPTIONS["KMI-30 Shariah Equity ETFs"]["volatility"]
    port_var = (
        (w_mm * v_mm) ** 2
        + (w_sk * v_sk) ** 2
        + (w_eq * v_eq) ** 2
        + 2 * 0.25 * (w_sk * v_sk) * (w_eq * v_eq)
    )
    return gross_return, float(np.sqrt(port_var))


def simulate_wealth_projection(
    initial_deposit: float,
    monthly_contribution: float,
    years: int,
    gross_annual_return: float,
    advisory_fee: float,
    inflation_rate: float,
) -> pd.DataFrame:
    """Project year-by-year compounding for BachatWise (net of fee) vs. idle bank cash."""
    net_annual_return = max(gross_annual_return - advisory_fee, 0.0)
    monthly_rate = net_annual_return / 12.0

    rows = []
    balance = float(initial_deposit)
    total_contributed = float(initial_deposit)
    cumulative_fees = 0.0

    rows.append({
        "Year": 0,
        "Total Contributed (PKR)": total_contributed,
        "BachatWise Net Value (PKR)": balance,
        "Idle Bank Cash (0% Nominal)": total_contributed,
        "Real Purchasing Power (PKR)": balance,
        "Cumulative Advisory Fee (PKR)": 0.0,
    })

    for yr in range(1, years + 1):
        for _ in range(12):
            balance += monthly_contribution
            total_contributed += monthly_contribution
            monthly_fee = balance * (advisory_fee / 12.0)
            cumulative_fees += monthly_fee
            balance *= (1.0 + monthly_rate)

        real_value = balance / ((1.0 + inflation_rate) ** yr)
        rows.append({
            "Year": yr,
            "Total Contributed (PKR)": round(total_contributed, 0),
            "BachatWise Net Value (PKR)": round(balance, 0),
            "Idle Bank Cash (0% Nominal)": round(total_contributed, 0),
            "Real Purchasing Power (PKR)": round(real_value, 0),
            "Cumulative Advisory Fee (PKR)": round(cumulative_fees, 0),
        })

    return pd.DataFrame(rows)


def calculate_shariah_obligations(
    portfolio_value: float,
    weights: dict,
    nisab_pkr: float,
    purification_ratio: float = PURIFICATION_RATIO,
) -> dict:
    """Estimate annual dividend purification charity and Nisab-adjusted Zakat."""
    equity_value = portfolio_value * weights["KMI-30 Shariah Equity ETFs"]
    annual_equity_dividends = equity_value * ASSET_ASSUMPTIONS["KMI-30 Shariah Equity ETFs"]["dividend_yield"]
    purification_charity = annual_equity_dividends * purification_ratio

    # Zakatable proxy: 100% of money market & Sukuk + 40% proxy for zakatable corporate current assets in ETFs
    zakatable_assets = (
        portfolio_value * weights["Islamic Money Market Funds"]
        + portfolio_value * weights["Govt. Ijarah Sukuk"]
        + equity_value * 0.40
    )
    zakat_payable = zakatable_assets * ZAKAT_RATE if portfolio_value >= nisab_pkr else 0.0

    return {
        "equity_value": equity_value,
        "annual_dividends": annual_equity_dividends,
        "purification_charity": purification_charity,
        "zakatable_assets": zakatable_assets,
        "zakat_payable": zakat_payable,
        "above_nisab": portfolio_value >= nisab_pkr,
    }


def simulate_drift_rebalancing(
    portfolio_value: float,
    target_weights: dict,
    mm_shock_pct: float,
    sukuk_shock_pct: float,
    equity_shock_pct: float,
) -> tuple:
    """Simulate market price movements and check whether ±5% drift rebalancing triggers."""
    shocks = {
        "Islamic Money Market Funds": mm_shock_pct / 100.0,
        "Govt. Ijarah Sukuk": sukuk_shock_pct / 100.0,
        "KMI-30 Shariah Equity ETFs": equity_shock_pct / 100.0,
    }

    drifted_values = {
        asset: portfolio_value * target_weights[asset] * (1.0 + shocks[asset])
        for asset in target_weights
    }
    new_total = sum(drifted_values.values())
    if new_total <= 0:
        new_total = 1.0

    records = []
    max_abs_drift = 0.0
    for asset in target_weights:
        t_w = target_weights[asset]
        d_w = drifted_values[asset] / new_total
        drift = d_w - t_w
        max_abs_drift = max(max_abs_drift, abs(drift))
        target_pkr = new_total * t_w
        trade_pkr = target_pkr - drifted_values[asset]
        records.append({
            "Asset Class": asset,
            "Target Weight (%)": round(t_w * 100, 1),
            "Drifted Weight (%)": round(d_w * 100, 1),
            "Drift (% pts)": round(drift * 100, 1),
            "Current Value (PKR)": round(drifted_values[asset], 0),
            "Rebalance Trade (PKR)": round(trade_pkr, 0),
            "Action": "Buy" if trade_pkr > 100 else ("Sell" if trade_pkr < -100 else "Hold"),
        })

    rebalance_triggered = max_abs_drift > DRIFT_THRESHOLD
    return pd.DataFrame(records), rebalance_triggered, new_total


def compute_platform_economics(
    active_users: int,
    avg_aum_per_user: float,
    advisory_fee_pct: float,
    plus_adoption_pct: float,
    plus_annual_price: float,
    partner_amc_share_pct: float,
    amc_trail_pct: float,
    fixed_tech_cost: float,
    api_cost_per_user: float,
    cac_per_user: float,
    compliance_audit_cost: float,
) -> dict:
    """Compute BachatWise annual revenue, operating costs, and EBITDA matching Assignment 3."""
    total_aum = active_users * avg_aum_per_user
    advisory_rev = total_aum * (advisory_fee_pct / 100.0)
    plus_subscribers = int(round(active_users * (plus_adoption_pct / 100.0)))
    plus_rev = plus_subscribers * plus_annual_price
    eligible_amc_aum = total_aum * (partner_amc_share_pct / 100.0)
    trail_rev = eligible_amc_aum * (amc_trail_pct / 100.0)
    total_revenue = advisory_rev + plus_rev + trail_rev

    api_kyc_cost = active_users * api_cost_per_user
    marketing_cost = active_users * cac_per_user
    total_costs = fixed_tech_cost + api_kyc_cost + marketing_cost + compliance_audit_cost
    ebitda = total_revenue - total_costs
    margin_pct = (ebitda / total_revenue * 100.0) if total_revenue > 0 else 0.0

    return {
        "total_aum": total_aum,
        "advisory_rev": advisory_rev,
        "plus_subscribers": plus_subscribers,
        "plus_rev": plus_rev,
        "trail_rev": trail_rev,
        "total_revenue": total_revenue,
        "fixed_tech_cost": fixed_tech_cost,
        "api_kyc_cost": api_kyc_cost,
        "marketing_cost": marketing_cost,
        "compliance_audit_cost": compliance_audit_cost,
        "total_costs": total_costs,
        "ebitda": ebitda,
        "margin_pct": margin_pct,
        "rev_per_user": total_revenue / active_users if active_users > 0 else 0.0,
        "cost_per_user": total_costs / active_users if active_users > 0 else 0.0,
        "profit_per_user": ebitda / active_users if active_users > 0 else 0.0,
    }


@st.cache_data
def load_sample_investors() -> pd.DataFrame:
    """Load synthetic user dataset from CSV (with safe fallback if missing)."""
    csv_path = Path(__file__).parent / "sample_investors.csv"
    if csv_path.exists():
        return pd.read_csv(csv_path)
    return pd.DataFrame([
        {"investor_id": "BW-1001", "persona_name": "Ayesha S.", "city": "Lahore", "age": 25, "segment": "Salaried", "goal": "Emergency Fund", "horizon_years": 2, "risk_score": 28, "profile": "Moderately Conservative", "initial_pkr": 25000, "monthly_contribution_pkr": 15000, "current_aum_pkr": 115000, "plus_subscriber": "Yes"},
        {"investor_id": "BW-1002", "persona_name": "Hamza T.", "city": "Islamabad", "age": 22, "segment": "Freelancer", "goal": "Long-Term Wealth", "horizon_years": 6, "risk_score": 74, "profile": "Growth", "initial_pkr": 15000, "monthly_contribution_pkr": 18000, "current_aum_pkr": 142000, "plus_subscriber": "Yes"},
    ])


# ---------------------------------------------------------------------------
# Sidebar: Investor Quick Setup & Educational Disclaimer
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(f"<h2 style='color:{NAVY}; margin-bottom:0;'>BachatWise</h2>", unsafe_allow_html=True)
    st.caption("Automated, Halal Wealth Building — Built for Pakistan’s Next Generation")
    st.divider()

    st.subheader("Investor Profile Setup")
    investor_name = st.text_input("Investor Name (Display Only)", value="Ayesha Siddiqui", max_chars=40)
    age = st.slider("Age (Years)", min_value=18, max_value=55, value=25)
    income_type = st.selectbox(
        "Income Pattern",
        [
            "Salaried (Fixed Monthly Income)",
            "Freelancer (Variable Remittances)",
            "University Student (Part-Time / Allowance)",
        ],
    )
    goal_name = st.selectbox(
        "Primary Financial Goal",
        ["Emergency Fund", "Higher Education", "Home Down Payment", "Long-Term Halal Wealth"],
        index=3,
    )
    horizon_years = st.slider("Investment Horizon (Years)", min_value=1, max_value=20, value=5)

    st.divider()
    st.subheader("Funding Plan (via SBP Raast)")
    initial_deposit = st.number_input(
        "Initial Deposit (PKR, min 1,000)",
        min_value=1000,
        max_value=5000000,
        value=10000,
        step=1000,
    )

    if income_type == "Freelancer (Variable Remittances)":
        avg_remittance = st.number_input(
            "Avg. Monthly Freelance Payout (PKR)",
            min_value=10000,
            max_value=1500000,
            value=120000,
            step=5000,
        )
        auto_save_pct = st.slider("Freelance Auto-Save Rule (%)", min_value=5, max_value=50, value=15)
        monthly_contribution = int(round(avg_remittance * (auto_save_pct / 100.0)))
        st.info(f"Auto-Save Trigger: **PKR {monthly_contribution:,.0f}/month** ({auto_save_pct}% of payouts)")
    else:
        monthly_contribution = st.number_input(
            "Monthly Contribution (PKR)",
            min_value=1000,
            max_value=500000,
            value=10000,
            step=1000,
        )

    st.divider()
    st.warning(
        "**Educational Prototype Disclaimer:** BachatWise is an academic prototype built for "
        "*Financial Innovation and Technology* (Assignment 4). All return assumptions, Zakat estimates, "
        "and financial metrics are simulated and do **not** constitute investment, tax, or Shariah legal advice."
    )

# ---------------------------------------------------------------------------
# Main Header Banner
# ---------------------------------------------------------------------------
st.markdown(f"<h1 style='color:{NAVY}; margin-bottom:4px;'>BachatWise — Islamic Robo-Advisory Prototype</h1>", unsafe_allow_html=True)
st.markdown(
    "A working fintech prototype implementing the **Robo-Advisory and Wealth Tech** model from Assignment 3: "
    "algorithmic Shariah risk profiling, micro-investing via Raast (from PKR 1,000), automated ±5% drift rebalancing, "
    "dividend purification & Zakat estimation, and platform revenue simulation."
)

# ---------------------------------------------------------------------------
# Four Structured Application Tabs
# ---------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "1. Risk Profiler & Halal Portfolio",
    "2. Wealth Growth, Purification & Zakat",
    "3. Auto-Rebalance & Sample Users",
    "4. Platform Revenue Simulator",
])

# ===========================================================================
# TAB 1: Algorithmic Risk Profiler & Model Portfolio Allocation
# ===========================================================================
with tab1:
    st.subheader("Step 1: Behavioral Risk Assessment & Shariah Portfolio Recommendation")
    col_q1, col_q2 = st.columns(2)
    with col_q1:
        drawdown_reaction = st.radio(
            "If Pakistan's KMI-30 Shariah index drops 15% in one month, what would you do?",
            [
                "Withdraw everything immediately to avoid losses",
                "Pause deposits and wait until the market recovers",
                "Stay invested and continue regular Raast deposits",
                "Invest extra cash to buy KMI-30 ETFs at lower prices",
            ],
            index=2,
        )
    with col_q2:
        knowledge_level = st.radio(
            "How familiar are you with mutual funds, Sukuk, and PSX ETFs?",
            [
                "Beginner (First-time investor)",
                "Intermediate (Know mutual funds / Sukuk)",
                "Experienced (Familiar with PSX / ETFs)",
            ],
            index=1,
        )

    risk_score = compute_risk_score(age, horizon_years, income_type, drawdown_reaction, knowledge_level)
    profile_name, portfolio_cfg = select_portfolio(risk_score)
    weights = portfolio_cfg["weights"]
    gross_return, est_volatility = portfolio_expected_metrics(weights)
    net_return = gross_return - ADVISORY_FEE_RATE

    st.divider()
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Risk Score", f"{risk_score} / 100")
    m2.metric("Assigned Halal Profile", profile_name)
    m3.metric("Expected Net Return (p.a.)", f"{net_return * 100:.2f}%", delta=f"-{ADVISORY_FEE_RATE*100:.2f}% advisory fee")
    m4.metric("Est. Annual Volatility", f"{est_volatility * 100:.2f}%")

    st.success(f"**Recommendation for {investor_name or 'Investor'} ({goal_name}):** {portfolio_cfg['summary']}")

    col_chart, col_tbl = st.columns([1.2, 1.0])
    with col_chart:
        fig_alloc, ax = plt.subplots(figsize=(6.0, 3.4))
        assets = list(weights.keys())
        pct_vals = [weights[a] * 100 for a in assets]
        colors = [SLATE_LIGHT, STEEL, NAVY]
        bars = ax.barh(assets, pct_vals, color=colors, height=0.52)
        ax.set_xlim(0, 105)
        ax.set_xlabel("Target Allocation (%)", fontsize=9.5)
        ax.set_title(f"{profile_name} Shariah Portfolio Allocation", fontsize=11, fontweight="bold", color=NAVY)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        for bar, val in zip(bars, pct_vals):
            ax.text(val + 1.5, bar.get_y() + bar.get_height() / 2, f"{val:.0f}%", va="center", fontsize=9.5, fontweight="bold")
        plt.tight_layout()
        st.pyplot(fig_alloc)
        plt.close(fig_alloc)

    with col_tbl:
        alloc_df = pd.DataFrame([
            {
                "Shariah Asset Class": a,
                "Weight (%)": f"{weights[a]*100:.0f}%",
                "Initial Allocation (PKR)": f"{initial_deposit * weights[a]:,.0f}",
                "Monthly Sweep (PKR)": f"{monthly_contribution * weights[a]:,.0f}",
                "Expected Yield": f"{ASSET_ASSUMPTIONS[a]['expected_return']*100:.1f}%",
            }
            for a in assets
        ])
        st.markdown("**Initial & Monthly Allocation Breakdown (0% Front-End Load)**")
        st.dataframe(alloc_df, use_container_width=True, hide_index=True)
        st.caption("Custody Note: All underlying Islamic fund units and KMI-30 ETFs are ring-fenced in the investor's CDC sub-account.")

# ===========================================================================
# TAB 2: Wealth Projection, Dividend Purification & Zakat Estimator
# ===========================================================================
with tab2:
    st.subheader("Step 2: Compound Wealth Projection & Islamic Compliance Tools")

    c_inp1, c_inp2 = st.columns(2)
    with c_inp1:
        inflation_pct = st.slider("Assumed Annual Inflation in Pakistan (%)", min_value=4.0, max_value=20.0, value=9.0, step=0.5)
    with c_inp2:
        nisab_pkr = st.number_input("Estimated Silver Nisab Threshold (PKR)", min_value=50000, max_value=1000000, value=180000, step=10000)

    proj_df = simulate_wealth_projection(
        initial_deposit=initial_deposit,
        monthly_contribution=monthly_contribution,
        years=horizon_years,
        gross_annual_return=gross_return,
        advisory_fee=ADVISORY_FEE_RATE,
        inflation_rate=inflation_pct / 100.0,
    )

    final_row = proj_df.iloc[-1]
    final_value = final_row["BachatWise Net Value (PKR)"]
    total_contributed = final_row["Total Contributed (PKR)"]
    total_profit = final_value - total_contributed
    total_fees_paid = final_row["Cumulative Advisory Fee (PKR)"]

    k1, k2, k3, k4 = st.columns(4)
    k1.metric(f"Projected Value (Year {horizon_years})", f"PKR {final_value:,.0f}")
    k2.metric("Total Cash Contributed", f"PKR {total_contributed:,.0f}")
    k3.metric("Estimated Halal Profit", f"PKR {total_profit:,.0f}", delta=f"+{(total_profit/total_contributed*100):.1f}% gain" if total_contributed > 0 else "0%")
    k4.metric("Real Value (Inflation-Adjusted)", f"PKR {final_row['Real Purchasing Power (PKR)']:,.0f}")

    fig_growth, ax2 = plt.subplots(figsize=(9.5, 3.8))
    ax2.plot(proj_df["Year"], proj_df["BachatWise Net Value (PKR)"] / 1000, marker="o", linewidth=2.4, color=NAVY, label="BachatWise Halal Portfolio (Net of 0.75% Fee)")
    ax2.plot(proj_df["Year"], proj_df["Idle Bank Cash (0% Nominal)"] / 1000, linestyle="--", linewidth=1.8, color="#64748B", label="Idle Bank Account / BC (0% Return)")
    ax2.plot(proj_df["Year"], proj_df["Real Purchasing Power (PKR)"] / 1000, linestyle=":", linewidth=2.0, color=EMERALD, label=f"Inflation-Adjusted Value ({inflation_pct:.1f}% CPI)")
    ax2.fill_between(
        proj_df["Year"],
        proj_df["Idle Bank Cash (0% Nominal)"] / 1000,
        proj_df["BachatWise Net Value (PKR)"] / 1000,
        color=STEEL,
        alpha=0.12,
    )
    ax2.set_title(f"{horizon_years}-Year Wealth Growth Projection ({profile_name} Portfolio)", fontsize=11.5, fontweight="bold", color=NAVY)
    ax2.set_xlabel("Investment Year")
    ax2.set_ylabel("Portfolio Value (PKR Thousands)")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(frameon=False, loc="upper left")
    plt.tight_layout()
    st.pyplot(fig_growth)
    plt.close(fig_growth)

    st.divider()
    st.markdown("### Automated Shariah Purification & Annual Zakat Estimator (at Final Year Balance)")
    shariah = calculate_shariah_obligations(final_value, weights, nisab_pkr)

    s1, s2, s3 = st.columns(3)
    s1.metric("Est. Annual Equity Dividends", f"PKR {shariah['annual_dividends']:,.0f}")
    s2.metric("Dividend Charity Purification (1.5%)", f"PKR {shariah['purification_charity']:,.0f}")
    s3.metric(
        "Estimated Annual Zakat (2.5%)",
        f"PKR {shariah['zakat_payable']:,.0f}",
        delta="Above Nisab" if shariah["above_nisab"] else "Below Nisab (PKR 0)",
    )

    with st.expander("View Year-by-Year Projection Schedule"):
        st.dataframe(proj_df, use_container_width=True, hide_index=True)
        st.caption(f"Total cumulative advisory fees over {horizon_years} years: PKR {total_fees_paid:,.0f} (0% front-end sales load).")

# ===========================================================================
# TAB 3: ±5% Drift Rebalancing Simulator & Synthetic User Explorer
# ===========================================================================
with tab3:
    st.subheader("Step 3: Automated ±5% Drift-Rebalancing Engine")
    st.markdown(
        "Simulate market shocks below to see how BachatWise detects portfolio drift beyond the **±5 percentage point** "
        "threshold and calculates exact Buy/Sell orders to restore your target halal weights."
    )

    demo_balance = st.number_input("Current Portfolio Balance to Test (PKR)", min_value=5000, max_value=10000000, value=100000, step=5000)
    sh1, sh2, sh3 = st.columns(3)
    with sh1:
        mm_shock = st.slider("Islamic Money Market Change (%)", min_value=-5, max_value=20, value=6)
    with sh2:
        sukuk_shock = st.slider("Govt. Ijarah Sukuk Change (%)", min_value=-10, max_value=25, value=8)
    with sh3:
        eq_shock = st.slider("KMI-30 Shariah Equity Change (%)", min_value=-35, max_value=50, value=28)

    drift_df, triggered, updated_val = simulate_drift_rebalancing(demo_balance, weights, mm_shock, sukuk_shock, eq_shock)

    if triggered:
        st.warning(
            f"**Auto-Rebalance Triggered!** At least one asset class drifted more than ±5.0% from your "
            f"{profile_name} target. Portfolio value moved to **PKR {updated_val:,.0f}**; executing automated trades below."
        )
    else:
        st.success(
            f"**Within Tolerance Band (±5%):** No rebalancing trades needed right now. "
            f"Updated portfolio value is **PKR {updated_val:,.0f}**."
        )

    st.dataframe(drift_df, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("Simulated BachatWise User Cohort (Synthetic Dataset)")
    df_users = load_sample_investors()
    seg_filter = st.multiselect(
        "Filter Synthetic Users by Segment",
        options=sorted(df_users["segment"].unique().tolist()),
        default=sorted(df_users["segment"].unique().tolist()),
    )
    filtered_users = df_users[df_users["segment"].isin(seg_filter)] if seg_filter else df_users

    u1, u2, u3 = st.columns(3)
    u1.metric("Filtered Sample Users", f"{len(filtered_users)}")
    u2.metric("Combined Sample AUM", f"PKR {filtered_users['current_aum_pkr'].sum():,.0f}")
    u3.metric("Average Risk Score", f"{filtered_users['risk_score'].mean():.1f} / 100")

    st.dataframe(filtered_users, use_container_width=True, hide_index=True)

# ===========================================================================
# TAB 4: Platform Revenue Model & Unit Economics Simulator (Matches Assignment 3)
# ===========================================================================
with tab4:
    st.subheader("Step 4: BachatWise Business & Revenue Model Simulator")
    st.markdown(
        "Default inputs match the **Assignment 3 Year-1 worked example** (10,000 active investors, PKR 75,000 avg. AUM, "
        "0.75% advisory fee, 20% BachatWise Plus adoption at PKR 3,000/year, and 0.25% partner AMC trail on 60% of AUM). "
        "Adjust sliders to stress-test profitability and operating leverage."
    )

    rc1, rc2, rc3 = st.columns(3)
    with rc1:
        active_users = st.slider("Active Investors", min_value=1000, max_value=50000, value=10000, step=1000)
        avg_aum = st.slider("Avg. Portfolio Balance / User (PKR)", min_value=10000, max_value=300000, value=75000, step=5000)
        advisory_fee_pct = st.slider("Annual Advisory Fee (% of AUM)", min_value=0.25, max_value=1.50, value=0.75, step=0.05)
    with rc2:
        plus_adoption_pct = st.slider("BachatWise Plus Adoption (%)", min_value=0, max_value=50, value=20, step=1)
        plus_annual_price = st.number_input("Plus Subscription Price (PKR/Year)", min_value=1200, max_value=12000, value=3000, step=300)
        partner_amc_share_pct = st.slider("AUM in Partner AMC Funds (%)", min_value=0, max_value=100, value=60, step=5)
    with rc3:
        amc_trail_pct = st.slider("Partner AMC Trail Rate (%)", min_value=0.0, max_value=0.50, value=0.25, step=0.05)
        cac_per_user = st.number_input("Customer Acquisition Cost (PKR/User)", min_value=50, max_value=1000, value=200, step=50)
        api_cost_per_user = st.number_input("Cloud, NADRA e-KYC & Raast API Cost (PKR/User)", min_value=50, max_value=600, value=240, step=20)

    fixed_tech_cost = 4_800_000.0
    compliance_audit_cost = 1_800_000.0

    econ = compute_platform_economics(
        active_users=active_users,
        avg_aum_per_user=avg_aum,
        advisory_fee_pct=advisory_fee_pct,
        plus_adoption_pct=plus_adoption_pct,
        plus_annual_price=plus_annual_price,
        partner_amc_share_pct=partner_amc_share_pct,
        amc_trail_pct=amc_trail_pct,
        fixed_tech_cost=fixed_tech_cost,
        api_cost_per_user=api_cost_per_user,
        cac_per_user=cac_per_user,
        compliance_audit_cost=compliance_audit_cost,
    )

    st.divider()
    e1, e2, e3, e4 = st.columns(4)
    e1.metric("Total Platform AUM", f"PKR {econ['total_aum']/1e6:,.1f} M")
    e2.metric("Annual Revenue", f"PKR {econ['total_revenue']:,.0f}", delta=f"PKR {econ['rev_per_user']:,.0f} / user")
    e3.metric("Annual Operating Costs", f"PKR {econ['total_costs']:,.0f}", delta=f"PKR {econ['cost_per_user']:,.0f} / user", delta_color="inverse")
    e4.metric("Net Operating Profit (EBITDA)", f"PKR {econ['ebitda']:,.0f}", delta=f"{econ['margin_pct']:.1f}% margin")

    col_rev_tbl, col_rev_chart = st.columns([1.15, 1.0])
    with col_rev_tbl:
        pnl_df = pd.DataFrame([
            {"Line Item": "Advisory Fee Revenue", "Per User / Yr (PKR)": round(econ["advisory_rev"]/active_users, 2), "Annual Total (PKR)": round(econ["advisory_rev"], 0)},
            {"Line Item": f"BachatWise Plus ({econ['plus_subscribers']:,} users)", "Per User / Yr (PKR)": round(econ["plus_rev"]/active_users, 2), "Annual Total (PKR)": round(econ["plus_rev"], 0)},
            {"Line Item": "Partner AMC Trail Rebate", "Per User / Yr (PKR)": round(econ["trail_rev"]/active_users, 2), "Annual Total (PKR)": round(econ["trail_rev"], 0)},
            {"Line Item": "TOTAL ANNUAL REVENUE", "Per User / Yr (PKR)": round(econ["rev_per_user"], 2), "Annual Total (PKR)": round(econ["total_revenue"], 0)},
            {"Line Item": "Engineering, Product & Support (Fixed)", "Per User / Yr (PKR)": -round(fixed_tech_cost/active_users, 2), "Annual Total (PKR)": -fixed_tech_cost},
            {"Line Item": "Cloud, NADRA e-KYC & Raast APIs", "Per User / Yr (PKR)": -round(econ["api_kyc_cost"]/active_users, 2), "Annual Total (PKR)": -econ["api_kyc_cost"]},
            {"Line Item": "Marketing & Acquisition (CAC)", "Per User / Yr (PKR)": -round(econ["marketing_cost"]/active_users, 2), "Annual Total (PKR)": -econ["marketing_cost"]},
            {"Line Item": "SECP, CDC & Shariah Audit (Fixed)", "Per User / Yr (PKR)": -round(compliance_audit_cost/active_users, 2), "Annual Total (PKR)": -compliance_audit_cost},
            {"Line Item": "TOTAL OPERATING COSTS", "Per User / Yr (PKR)": -round(econ["cost_per_user"], 2), "Annual Total (PKR)": -econ["total_costs"]},
            {"Line Item": "NET OPERATING PROFIT (EBITDA)", "Per User / Yr (PKR)": round(econ["profit_per_user"], 2), "Annual Total (PKR)": round(econ["ebitda"], 0)},
        ])
        st.markdown("**Annual Unit Economics & P&L Statement**")
        st.dataframe(pnl_df, use_container_width=True, hide_index=True)

    with col_rev_chart:
        fig_pnl, ax3 = plt.subplots(figsize=(6.0, 4.0))
        categories = ["Advisory\nFee", "Plus\nSub.", "AMC\nTrail", "Total\nRevenue", "Total\nCosts", "EBITDA"]
        values_m = [
            econ["advisory_rev"] / 1e6,
            econ["plus_rev"] / 1e6,
            econ["trail_rev"] / 1e6,
            econ["total_revenue"] / 1e6,
            econ["total_costs"] / 1e6,
            econ["ebitda"] / 1e6,
        ]
        bar_colors = [STEEL, STEEL, STEEL, NAVY, "#94A3B8", EMERALD if econ["ebitda"] >= 0 else "#B91C1C"]
        bars3 = ax3.bar(categories, values_m, color=bar_colors, width=0.58)
        ax3.axhline(0, color="#334155", linewidth=0.8)
        ax3.set_ylabel("PKR (Millions)")
        ax3.set_title("Revenue Streams vs. Costs & EBITDA", fontsize=11, fontweight="bold", color=NAVY)
        ax3.spines["top"].set_visible(False)
        ax3.spines["right"].set_visible(False)
        y_span = max(abs(v) for v in values_m) if values_m else 1.0
        for bar, val in zip(bars3, values_m):
            offset = y_span * 0.025 if val >= 0 else -y_span * 0.07
            ax3.text(bar.get_x() + bar.get_width() / 2, val + offset, f"{val:.2f}M", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
        plt.tight_layout()
        st.pyplot(fig_pnl)
        plt.close(fig_pnl)

st.divider()
st.caption(
    "BachatWise Educational Prototype  |  Financial Innovation and Technology (Assignment 4)  |  "
    "Not financial, tax, or Shariah legal advice. Uses simulated data only."
)
