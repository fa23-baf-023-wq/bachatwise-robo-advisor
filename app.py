"""
BachatWise — Shariah-Compliant Robo-Advisory Prototype (Assignment 4)
Course: Financial Innovation and Technology
Primary Fintech Model: Robo-Advisory and Wealth Tech

Upgraded Interactive Streamlit Application featuring:
- Modern Fintech UI/UX & One-Click Demo Personas
- Algorithmic Shariah Risk Profiler & Gauge Visualization
- Halal Portfolio Allocation & Compound Wealth Projection (Plotly)
- Automated ±5% Drift Rebalancing Simulator
- Dividend Purification & Nisab-Adjusted Zakat Estimator
- Built-in 12-Investor Pakistani Synthetic Cohort Explorer
- Platform Revenue, Unit Economics & Break-Even Simulator
"""

import math
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="BachatWise | Shariah Robo-Advisor",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Color Palette (Classic Navy, Steel Blue, Emerald Green, Warm Gold)
NAVY = "#0F2544"
NAVY_MID = "#1B365D"
STEEL = "#3B82F6"
SLATE_LIGHT = "#94A3B8"
EMERALD = "#10B981"
EMERALD_DARK = "#15803D"
GOLD = "#D97706"
CRIMSON = "#DC2626"

# ---------------------------------------------------------------------------
# Custom Fintech Styling (CSS)
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background-color: #F8FAFC;
    }

    /* Hero Banner */
    .hero-card {
        background: linear-gradient(135deg, #0F2544 0%, #1B365D 55%, #15803D 100%);
        padding: 1.8rem 2rem;
        border-radius: 16px;
        color: #FFFFFF;
        margin-bottom: 1.25rem;
        box-shadow: 0 10px 25px rgba(15, 37, 68, 0.14);
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 800;
        margin: 0 0 0.35rem 0;
        letter-spacing: -0.5px;
        color: #FFFFFF;
    }
    .hero-sub {
        font-size: 0.98rem;
        color: #E2E8F0;
        margin: 0 0 1rem 0;
        line-height: 1.5;
        max-width: 920px;
    }
    .badge-row {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }
    .hero-badge {
        background: rgba(255, 255, 255, 0.14);
        border: 1px solid rgba(255, 255, 255, 0.25);
        color: #FFFFFF;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        backdrop-filter: blur(4px);
    }

    /* Metric Cards */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #1B365D;
        padding: 1rem 1.1rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        color: #475569 !important;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.45rem !important;
        font-weight: 800 !important;
        color: #0F2544 !important;
    }

    /* Section Containers */
    .info-panel {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 1.15rem 1.35rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
    }
    .shariah-card {
        background: linear-gradient(135deg, #F0FDF4 0%, #FFFFFF 100%);
        border: 1px solid #BBF7D0;
        border-left: 4px solid #15803D;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-top: 0.5rem;
    }

    /* Styled Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #FFFFFF;
        padding: 6px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
        margin-bottom: 1rem;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 10px 18px;
        font-weight: 600;
        color: #475569;
    }
    .stTabs [aria-selected="true"] {
        background-color: #0F2544 !important;
        color: #FFFFFF !important;
    }

    /* Sidebar Polish */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }
    .sidebar-brand {
        background: linear-gradient(135deg, #0F2544, #1B365D);
        color: white;
        padding: 1rem 1.1rem;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Core Financial & Shariah Model Constants (Aligned with Assignment 3)
# ---------------------------------------------------------------------------
ASSET_ASSUMPTIONS = {
    "Islamic Money Market Funds": {"expected_return": 0.120, "volatility": 0.015, "dividend_yield": 0.000, "role": "High liquidity & daily halal yield"},
    "Govt. Ijarah Sukuk":         {"expected_return": 0.130, "volatility": 0.035, "dividend_yield": 0.000, "role": "Sovereign-backed Shariah fixed income"},
    "KMI-30 Shariah Equity ETFs": {"expected_return": 0.180, "volatility": 0.200, "dividend_yield": 0.065, "role": "Long-term PSX Shariah growth engine"},
}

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

ADVISORY_FEE_RATE = 0.0075   # 0.75% annual AUM fee (0% front-end load)
DRIFT_THRESHOLD = 0.05       # ±5 percentage points triggers automated rebalancing
PURIFICATION_RATIO = 0.015   # Illustrative 1.5% charity purification on equity dividends (<5% SECP cap)
ZAKAT_RATE = 0.025           # 2.5% annual Zakat rate

INCOME_OPTIONS = [
    "Salaried (Fixed Monthly Income)",
    "Freelancer (Variable Remittances)",
    "University Student (Part-Time / Allowance)",
]
GOAL_OPTIONS = [
    "Emergency Fund",
    "Higher Education",
    "Home Down Payment",
    "Long-Term Halal Wealth",
]
DRAWDOWN_OPTIONS = [
    "Withdraw everything immediately to avoid losses",
    "Pause deposits and wait until the market recovers",
    "Stay invested and continue regular Raast deposits",
    "Invest extra cash to buy KMI-30 ETFs at lower prices",
]
KNOWLEDGE_OPTIONS = [
    "Beginner (First-time investor)",
    "Intermediate (Know mutual funds / Sukuk)",
    "Experienced (Familiar with PSX / ETFs)",
]

# One-click demo personas for classroom / teacher walkthroughs
DEMO_PRESETS = {
    "Custom (Manual Input)": None,
    "Ayesha — Salaried (Lahore, Conservative)": {
        "investor_name": "Ayesha Siddiqui",
        "age": 27,
        "income_type": "Salaried (Fixed Monthly Income)",
        "goal_name": "Emergency Fund",
        "horizon_years": 2,
        "initial_deposit": 25000,
        "monthly_contribution": 15000,
        "avg_remittance": 120000,
        "auto_save_pct": 15,
        "drawdown_reaction": "Pause deposits and wait until the market recovers",
        "knowledge_level": "Beginner (First-time investor)",
    },
    "Hamza — Freelancer (Islamabad, Aggressive)": {
        "investor_name": "Hamza Tariq",
        "age": 23,
        "income_type": "Freelancer (Variable Remittances)",
        "goal_name": "Long-Term Halal Wealth",
        "horizon_years": 10,
        "initial_deposit": 30000,
        "monthly_contribution": 24000,
        "avg_remittance": 160000,
        "auto_save_pct": 15,
        "drawdown_reaction": "Invest extra cash to buy KMI-30 ETFs at lower prices",
        "knowledge_level": "Experienced (Familiar with PSX / ETFs)",
    },
    "Zainab — Student (Karachi, Balanced)": {
        "investor_name": "Zainab Malik",
        "age": 21,
        "income_type": "University Student (Part-Time / Allowance)",
        "goal_name": "Higher Education",
        "horizon_years": 4,
        "initial_deposit": 5000,
        "monthly_contribution": 5000,
        "avg_remittance": 40000,
        "auto_save_pct": 10,
        "drawdown_reaction": "Stay invested and continue regular Raast deposits",
        "knowledge_level": "Intermediate (Know mutual funds / Sukuk)",
    },
    "Bilal — Senior Engineer (Lahore, Growth)": {
        "investor_name": "Bilal Ahmed",
        "age": 34,
        "income_type": "Salaried (Fixed Monthly Income)",
        "goal_name": "Home Down Payment",
        "horizon_years": 7,
        "initial_deposit": 150000,
        "monthly_contribution": 40000,
        "avg_remittance": 220000,
        "auto_save_pct": 20,
        "drawdown_reaction": "Stay invested and continue regular Raast deposits",
        "knowledge_level": "Experienced (Familiar with PSX / ETFs)",
    },
}

DEFAULT_STATE = {
    "demo_preset": "Custom (Manual Input)",
    "investor_name": "Ayesha Siddiqui",
    "age": 25,
    "income_type": "Salaried (Fixed Monthly Income)",
    "goal_name": "Long-Term Halal Wealth",
    "horizon_years": 5,
    "initial_deposit": 15000,
    "monthly_contribution": 12000,
    "avg_remittance": 140000,
    "auto_save_pct": 15,
    "drawdown_reaction": "Stay invested and continue regular Raast deposits",
    "knowledge_level": "Intermediate (Know mutual funds / Sukuk)",
}

for _k, _v in DEFAULT_STATE.items():
    if _k not in st.session_state:
        st.session_state[_k] = _v


def apply_demo_preset() -> None:
    preset_name = st.session_state.get("demo_preset", "Custom (Manual Input)")
    preset = DEMO_PRESETS.get(preset_name)
    if preset:
        for k, v in preset.items():
            st.session_state[k] = v


# ---------------------------------------------------------------------------
# Financial & Shariah Calculation Functions
# ---------------------------------------------------------------------------
def compute_risk_score(age: int, horizon_years: int, income_stability: str, drawdown_reaction: str, knowledge_level: str) -> int:
    """Compute a deterministic risk score (1-100) from investor profile responses."""
    age_pts = 20 if age <= 24 else (16 if age <= 30 else (11 if age <= 40 else 6))
    horizon_pts = 30 if horizon_years >= 8 else (24 if horizon_years >= 5 else (16 if horizon_years >= 3 else (10 if horizon_years >= 2 else 4)))

    stability_map = {
        "Salaried (Fixed Monthly Income)": 15,
        "Freelancer (Variable Remittances)": 10,
        "University Student (Part-Time / Allowance)": 7,
    }
    drawdown_map = {
        "Withdraw everything immediately to avoid losses": 3,
        "Pause deposits and wait until the market recovers": 12,
        "Stay invested and continue regular Raast deposits": 20,
        "Invest extra cash to buy KMI-30 ETFs at lower prices": 25,
    }
    knowledge_map = {
        "Beginner (First-time investor)": 4,
        "Intermediate (Know mutual funds / Sukuk)": 7,
        "Experienced (Familiar with PSX / ETFs)": 10,
    }

    total_score = (
        age_pts
        + horizon_pts
        + stability_map.get(income_stability, 10)
        + drawdown_map.get(drawdown_reaction, 12)
        + knowledge_map.get(knowledge_level, 4)
    )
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
    """Project year-by-year compounding applying gross monthly return and explicit monthly advisory fee."""
    monthly_gross = gross_annual_return / 12.0
    monthly_fee_rate = advisory_fee / 12.0

    rows = []
    balance = float(initial_deposit)
    total_contributed = float(initial_deposit)
    cumulative_fees = 0.0

    rows.append({
        "Year": 0,
        "Total Contributed (PKR)": round(total_contributed, 0),
        "BachatWise Net Value (PKR)": round(balance, 0),
        "Idle Bank Cash (0% Nominal)": round(total_contributed, 0),
        "Real Purchasing Power (PKR)": round(balance, 0),
        "Cumulative Advisory Fee (PKR)": 0.0,
    })

    for yr in range(1, years + 1):
        for _ in range(12):
            balance += monthly_contribution
            total_contributed += monthly_contribution
            balance *= (1.0 + monthly_gross)
            fee_this_month = balance * monthly_fee_rate
            balance -= fee_this_month
            cumulative_fees += fee_this_month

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
    new_total = max(sum(drifted_values.values()), 1.0)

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
    return pd.DataFrame(records), rebalance_triggered, new_total, max_abs_drift * 100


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
    """Compute BachatWise annual revenue, operating costs, EBITDA, and break-even users."""
    total_aum = active_users * avg_aum_per_user
    advisory_rev = total_aum * (advisory_fee_pct / 100.0)
    plus_subscribers = int(round(active_users * (plus_adoption_pct / 100.0)))
    plus_rev = plus_subscribers * plus_annual_price
    eligible_amc_aum = total_aum * (partner_amc_share_pct / 100.0)
    trail_rev = eligible_amc_aum * (amc_trail_pct / 100.0)
    total_revenue = advisory_rev + plus_rev + trail_rev

    api_kyc_cost = active_users * api_cost_per_user
    marketing_cost = active_users * cac_per_user
    fixed_total = fixed_tech_cost + compliance_audit_cost
    total_costs = fixed_total + api_kyc_cost + marketing_cost
    ebitda = total_revenue - total_costs
    margin_pct = (ebitda / total_revenue * 100.0) if total_revenue > 0 else 0.0

    rev_per_user = total_revenue / active_users if active_users > 0 else 0.0
    var_cost_per_user = api_cost_per_user + cac_per_user
    contribution_per_user = rev_per_user - var_cost_per_user
    breakeven_users = math.ceil(fixed_total / contribution_per_user) if contribution_per_user > 0 else None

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
        "rev_per_user": rev_per_user,
        "cost_per_user": total_costs / active_users if active_users > 0 else 0.0,
        "profit_per_user": ebitda / active_users if active_users > 0 else 0.0,
        "breakeven_users": breakeven_users,
        "contribution_per_user": contribution_per_user,
    }


@st.cache_data
def get_synthetic_investor_cohort() -> pd.DataFrame:
    """Rich, self-contained synthetic cohort of 12 Pakistani retail investors for clear demonstration."""
    data = [
        {"Investor ID": "BW-1001", "Name": "Ayesha Siddiqui", "City": "Lahore", "Age": 26, "Segment": "Salaried", "Financial Goal": "Emergency Fund", "Horizon (Yrs)": 2, "Risk Score": 32, "Assigned Portfolio": "Moderately Conservative", "Initial Deposit (PKR)": 25000, "Monthly Deposit (PKR)": 15000, "Current Balance (PKR)": 115000, "Plus Member": "Yes"},
        {"Investor ID": "BW-1002", "Name": "Hamza Tariq", "City": "Islamabad", "Age": 23, "Segment": "Freelancer", "Financial Goal": "Long-Term Wealth", "Horizon (Yrs)": 8, "Risk Score": 82, "Assigned Portfolio": "Aggressive Growth", "Initial Deposit (PKR)": 30000, "Monthly Deposit (PKR)": 22000, "Current Balance (PKR)": 195000, "Plus Member": "Yes"},
        {"Investor ID": "BW-1003", "Name": "Zainab Malik", "City": "Karachi", "Age": 21, "Segment": "Student", "Financial Goal": "Higher Education", "Horizon (Yrs)": 4, "Risk Score": 54, "Assigned Portfolio": "Balanced", "Initial Deposit (PKR)": 5000, "Monthly Deposit (PKR)": 5000, "Current Balance (PKR)": 42000, "Plus Member": "No"},
        {"Investor ID": "BW-1004", "Name": "Bilal Ahmed", "City": "Lahore", "Age": 34, "Segment": "Salaried", "Financial Goal": "Home Down Payment", "Horizon (Yrs)": 6, "Risk Score": 68, "Assigned Portfolio": "Growth", "Initial Deposit (PKR)": 150000, "Monthly Deposit (PKR)": 35000, "Current Balance (PKR)": 410000, "Plus Member": "Yes"},
        {"Investor ID": "BW-1005", "Name": "Hira Nawaz", "City": "Faisalabad", "Age": 28, "Segment": "Freelancer", "Financial Goal": "Long-Term Wealth", "Horizon (Yrs)": 7, "Risk Score": 71, "Assigned Portfolio": "Growth", "Initial Deposit (PKR)": 20000, "Monthly Deposit (PKR)": 18000, "Current Balance (PKR)": 164000, "Plus Member": "Yes"},
        {"Investor ID": "BW-1006", "Name": "Usman Qureshi", "City": "Karachi", "Age": 42, "Segment": "Salaried", "Financial Goal": "Emergency Fund", "Horizon (Yrs)": 2, "Risk Score": 18, "Assigned Portfolio": "Conservative", "Initial Deposit (PKR)": 100000, "Monthly Deposit (PKR)": 20000, "Current Balance (PKR)": 260000, "Plus Member": "No"},
        {"Investor ID": "BW-1007", "Name": "Saadullah Khan", "City": "Peshawar", "Age": 22, "Segment": "Student", "Financial Goal": "Higher Education", "Horizon (Yrs)": 3, "Risk Score": 48, "Assigned Portfolio": "Balanced", "Initial Deposit (PKR)": 3000, "Monthly Deposit (PKR)": 4000, "Current Balance (PKR)": 29000, "Plus Member": "No"},
        {"Investor ID": "BW-1008", "Name": "Mariam Farooq", "City": "Islamabad", "Age": 31, "Segment": "Salaried", "Financial Goal": "Home Down Payment", "Horizon (Yrs)": 5, "Risk Score": 59, "Assigned Portfolio": "Balanced", "Initial Deposit (PKR)": 80000, "Monthly Deposit (PKR)": 25000, "Current Balance (PKR)": 235000, "Plus Member": "Yes"},
        {"Investor ID": "BW-1009", "Name": "Daniyal Raza", "City": "Lahore", "Age": 24, "Segment": "Freelancer", "Financial Goal": "Long-Term Wealth", "Horizon (Yrs)": 10, "Risk Score": 88, "Assigned Portfolio": "Aggressive Growth", "Initial Deposit (PKR)": 40000, "Monthly Deposit (PKR)": 30000, "Current Balance (PKR)": 285000, "Plus Member": "Yes"},
        {"Investor ID": "BW-1010", "Name": "Sana Javed", "City": "Multan", "Age": 29, "Segment": "Salaried", "Financial Goal": "Emergency Fund", "Horizon (Yrs)": 2, "Risk Score": 36, "Assigned Portfolio": "Moderately Conservative", "Initial Deposit (PKR)": 15000, "Monthly Deposit (PKR)": 10000, "Current Balance (PKR)": 88000, "Plus Member": "No"},
        {"Investor ID": "BW-1011", "Name": "Hassan Raza", "City": "Karachi", "Age": 20, "Segment": "Student", "Financial Goal": "Long-Term Wealth", "Horizon (Yrs)": 6, "Risk Score": 64, "Assigned Portfolio": "Growth", "Initial Deposit (PKR)": 2000, "Monthly Deposit (PKR)": 3500, "Current Balance (PKR)": 24000, "Plus Member": "No"},
        {"Investor ID": "BW-1012", "Name": "Fariha Sheikh", "City": "Rawalpindi", "Age": 36, "Segment": "Freelancer", "Financial Goal": "Home Down Payment", "Horizon (Yrs)": 5, "Risk Score": 52, "Assigned Portfolio": "Balanced", "Initial Deposit (PKR)": 50000, "Monthly Deposit (PKR)": 20000, "Current Balance (PKR)": 192000, "Plus Member": "No"},
    ]
    return pd.DataFrame(data)


# ---------------------------------------------------------------------------
# Sidebar: Branding, One-Click Demo Personas & Funding Setup
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div style="font-size:1.35rem; font-weight:800; letter-spacing:-0.3px;">🌙 BachatWise</div>
            <div style="font-size:0.8rem; color:#CBD5E1; margin-top:2px;">
                Automated Halal Wealth Tech • Pakistan
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("#### ⚡ Quick Demo Persona")
    st.selectbox(
        "Load a sample Pakistani investor:",
        options=list(DEMO_PRESETS.keys()),
        key="demo_preset",
        on_change=apply_demo_preset,
        help="Instantly populates the simulator with a realistic investor profile for live demos.",
    )

    st.divider()
    st.markdown("#### 👤 Investor Profile")
    investor_name = st.text_input("Investor Name", max_chars=40, key="investor_name")
    age = st.slider("Age (Years)", min_value=18, max_value=55, key="age")
    income_type = st.selectbox("Income Pattern", INCOME_OPTIONS, key="income_type")
    goal_name = st.selectbox("Primary Financial Goal", GOAL_OPTIONS, key="goal_name")
    horizon_years = st.slider("Investment Horizon (Years)", min_value=1, max_value=20, key="horizon_years")

    st.divider()
    st.markdown("#### 💳 Funding Plan (SBP Raast)")
    initial_deposit = st.number_input(
        "Initial Deposit (PKR, min 1,000)",
        min_value=1000,
        max_value=5000000,
        step=1000,
        key="initial_deposit",
    )

    if income_type == "Freelancer (Variable Remittances)":
        avg_remittance = st.number_input(
            "Avg. Monthly Freelance Payout (PKR)",
            min_value=10000,
            max_value=1500000,
            step=5000,
            key="avg_remittance",
        )
        auto_save_pct = st.slider("Freelance Auto-Save Rule (%)", min_value=5, max_value=50, key="auto_save_pct")
        monthly_contribution = int(round(avg_remittance * (auto_save_pct / 100.0)))
        st.info(f"⚡ Auto-Save Rule Active: **PKR {monthly_contribution:,.0f}/month** ({auto_save_pct}% of payouts)")
    else:
        monthly_contribution = st.number_input(
            "Monthly Contribution (PKR)",
            min_value=1000,
            max_value=500000,
            step=1000,
            key="monthly_contribution",
        )

    st.divider()
    st.caption(
        "**Academic Prototype Disclaimer:** Built for *Financial Innovation & Technology* (Assignment 4). "
        "All returns, Zakat calculations, and investor records are simulated for educational demonstration."
    )

# ---------------------------------------------------------------------------
# Main Hero Header
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">BachatWise — Islamic Robo-Advisory Prototype</div>
        <div class="hero-sub">
            An algorithmic Shariah-compliant WealthTech platform for Pakistan: automated behavioral risk profiling,
            micro-investing via SBP Raast (from PKR 1,000), ±5% drift rebalancing, dividend purification & Zakat estimation,
            and live business unit economics.
        </div>
        <div class="badge-row">
            <span class="hero-badge">✓ 100% Shariah-Screened</span>
            <span class="hero-badge">✓ SBP Raast Micro-Investing</span>
            <span class="hero-badge">✓ 0% Front-End Load (0.75% AUM Fee)</span>
            <span class="hero-badge">✓ CDC Ring-Fenced Custody</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Four Structured Application Tabs
# ---------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "🎯 1. Risk Profiler & Portfolio",
    "📈 2. Wealth Growth & Zakat",
    "⚖️ 3. Auto-Rebalance & Sample Users",
    "💼 4. Platform Revenue & Break-Even",
])

# ===========================================================================
# TAB 1: Algorithmic Risk Profiler & Model Portfolio Allocation
# ===========================================================================
with tab1:
    st.markdown("### Behavioral Risk Assessment")
    col_q1, col_q2 = st.columns(2)
    with col_q1:
        drawdown_reaction = st.radio(
            "If Pakistan's KMI-30 Shariah index drops 15% in one month, what would you do?",
            DRAWDOWN_OPTIONS,
            key="drawdown_reaction",
        )
    with col_q2:
        knowledge_level = st.radio(
            "How familiar are you with mutual funds, Sukuk, and PSX ETFs?",
            KNOWLEDGE_OPTIONS,
            key="knowledge_level",
        )

    risk_score = compute_risk_score(age, horizon_years, income_type, drawdown_reaction, knowledge_level)
    profile_name, portfolio_cfg = select_portfolio(risk_score)
    weights = portfolio_cfg["weights"]
    gross_return, est_volatility = portfolio_expected_metrics(weights)
    net_return = gross_return - ADVISORY_FEE_RATE

    st.divider()
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Algorithmic Risk Score", f"{risk_score} / 100")
    m2.metric("Assigned Shariah Profile", profile_name)
    m3.metric("Expected Net Return (p.a.)", f"{net_return * 100:.2f}%", delta=f"-{ADVISORY_FEE_RATE*100:.2f}% fee")
    m4.metric("Est. Annual Volatility", f"{est_volatility * 100:.2f}%")

    st.success(f"**Personalized Strategy for {investor_name or 'Investor'} ({goal_name}):** {portfolio_cfg['summary']}")

    col_gauge, col_donut = st.columns([1.0, 1.15])

    with col_gauge:
        fig_gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=risk_score,
                number={"suffix": " / 100", "font": {"size": 30, "color": NAVY}},
                title={"text": f"<b>Risk Score Meter</b><br><span style='font-size:13px;color:#475569'>{profile_name} Tier</span>", "font": {"size": 16, "color": NAVY}},
                gauge={
                    "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#64748B"},
                    "bar": {"color": NAVY_MID, "thickness": 0.28},
                    "bgcolor": "white",
                    "borderwidth": 1,
                    "bordercolor": "#E2E8F0",
                    "steps": [
                        {"range": [0, 20], "color": "#E2E8F0"},
                        {"range": [20, 40], "color": "#BFDBFE"},
                        {"range": [40, 60], "color": "#93C5FD"},
                        {"range": [60, 80], "color": "#6EE7B7"},
                        {"range": [80, 100], "color": "#34D399"},
                    ],
                },
            )
        )
        fig_gauge.update_layout(height=310, margin=dict(l=20, r=20, t=55, b=15), paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})

    with col_donut:
        assets = list(weights.keys())
        pct_vals = [weights[a] * 100 for a in assets]
        fig_donut = go.Figure(
            data=[
                go.Pie(
                    labels=assets,
                    values=pct_vals,
                    hole=0.55,
                    marker=dict(colors=["#94A3B8", STEEL, NAVY_MID], line=dict(color="#FFFFFF", width=2)),
                    textinfo="percent",
                    hovertemplate="<b>%{label}</b><br>Target Weight: %{value:.0f}%<extra></extra>",
                )
            ]
        )
        fig_donut.update_layout(
            title=dict(text=f"<b>{profile_name} Halal Asset Mix</b>", x=0.02, font=dict(size=15, color=NAVY)),
            height=310,
            margin=dict(l=10, r=10, t=45, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5),
            annotations=[dict(text=f"<b>{net_return*100:.1f}%</b><br>Net p.a.", x=0.5, y=0.5, font_size=14, showarrow=False, font_color=NAVY)],
        )
        st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})

    st.markdown("#### Initial & Monthly Raast Deployment Breakdown (0% Front-End Load)")
    alloc_df = pd.DataFrame([
        {
            "Shariah Asset Class": a,
            "Strategic Role": ASSET_ASSUMPTIONS[a]["role"],
            "Target Weight": f"{weights[a]*100:.0f}%",
            "Initial Allocation (PKR)": f"PKR {initial_deposit * weights[a]:,.0f}",
            "Monthly Sweep (PKR)": f"PKR {monthly_contribution * weights[a]:,.0f}",
            "Expected Yield (Gross)": f"{ASSET_ASSUMPTIONS[a]['expected_return']*100:.1f}%",
        }
        for a in assets
    ])
    st.dataframe(alloc_df, use_container_width=True, hide_index=True)

    with st.expander("Compare All 5 BachatWise Shariah Model Portfolios"):
        compare_rows = []
        for pname, pcfg in MODEL_PORTFOLIOS.items():
            g_ret, vol = portfolio_expected_metrics(pcfg["weights"])
            compare_rows.append({
                "Portfolio Tier": pname,
                "Risk Score Range": f"{pcfg['score_range'][0]}–{pcfg['score_range'][1]}",
                "Money Market": f"{pcfg['weights']['Islamic Money Market Funds']*100:.0f}%",
                "Ijarah Sukuk": f"{pcfg['weights']['Govt. Ijarah Sukuk']*100:.0f}%",
                "KMI-30 Equity": f"{pcfg['weights']['KMI-30 Shariah Equity ETFs']*100:.0f}%",
                "Expected Net Return": f"{(g_ret - ADVISORY_FEE_RATE)*100:.2f}%",
                "Est. Volatility": f"{vol*100:.2f}%",
            })
        st.dataframe(pd.DataFrame(compare_rows), use_container_width=True, hide_index=True)

# ===========================================================================
# TAB 2: Wealth Projection, Dividend Purification & Zakat Estimator
# ===========================================================================
with tab2:
    st.markdown("### Compound Wealth Growth vs. Idle Bank Savings")
    c_inp1, c_inp2 = st.columns(2)
    with c_inp1:
        inflation_pct = st.slider("Assumed Annual Inflation in Pakistan (%)", min_value=4.0, max_value=20.0, value=9.0, step=0.5)
    with c_inp2:
        nisab_pkr = st.number_input("Silver Nisab Threshold for Zakat (PKR)", min_value=50000, max_value=1000000, value=180000, step=10000)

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
    gain_pct = (total_profit / total_contributed * 100.0) if total_contributed > 0 else 0.0

    k1, k2, k3, k4 = st.columns(4)
    k1.metric(f"Projected Value (Year {horizon_years})", f"PKR {final_value:,.0f}")
    k2.metric("Total Cash Contributed", f"PKR {total_contributed:,.0f}")
    k3.metric("Estimated Halal Profit", f"PKR {total_profit:,.0f}", delta=f"+{gain_pct:.1f}% net gain")
    k4.metric("Inflation-Adjusted Value", f"PKR {final_row['Real Purchasing Power (PKR)']:,.0f}")

    fig_growth = go.Figure()
    fig_growth.add_trace(
        go.Scatter(
            x=proj_df["Year"],
            y=proj_df["BachatWise Net Value (PKR)"],
            mode="lines+markers",
            name="BachatWise Halal Portfolio (Net of 0.75% Fee)",
            line=dict(color=NAVY_MID, width=3),
            fill="tozeroy",
            fillcolor="rgba(59, 130, 246, 0.10)",
            hovertemplate="Year %{x}<br><b>BachatWise Net:</b> PKR %{y:,.0f}<extra></extra>",
        )
    )
    fig_growth.add_trace(
        go.Scatter(
            x=proj_df["Year"],
            y=proj_df["Real Purchasing Power (PKR)"],
            mode="lines+markers",
            name=f"Real Purchasing Power ({inflation_pct:.1f}% CPI)",
            line=dict(color=EMERALD_DARK, width=2.4, dash="dot"),
            hovertemplate="Year %{x}<br><b>Real Value:</b> PKR %{y:,.0f}<extra></extra>",
        )
    )
    fig_growth.add_trace(
        go.Scatter(
            x=proj_df["Year"],
            y=proj_df["Idle Bank Cash (0% Nominal)"],
            mode="lines",
            name="Idle Bank Account / Committee (0% Return)",
            line=dict(color="#64748B", width=2, dash="dash"),
            hovertemplate="Year %{x}<br><b>Cash Contributed:</b> PKR %{y:,.0f}<extra></extra>",
        )
    )
    fig_growth.update_layout(
        title=dict(text=f"<b>{horizon_years}-Year Compounding Trajectory ({profile_name} Portfolio)</b>", font=dict(size=15, color=NAVY)),
        xaxis_title="Investment Year",
        yaxis_title="Portfolio Value (PKR)",
        hovermode="x unified",
        height=400,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(gridcolor="#E2E8F0", tickformat=","),
        xaxis=dict(dtick=1, gridcolor="#F1F5F9"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        margin=dict(l=20, r=20, t=65, b=20),
    )
    st.plotly_chart(fig_growth, use_container_width=True, config={"displayModeBar": False})

    st.divider()
    st.markdown("### 🕌 Automated Shariah Purification & Zakat Estimator (Year-End Projection)")
    shariah = calculate_shariah_obligations(final_value, weights, nisab_pkr)

    s1, s2, s3 = st.columns(3)
    s1.metric("Est. Annual Equity Dividends", f"PKR {shariah['annual_dividends']:,.0f}")
    s2.metric("Charity Purification (1.5%)", f"PKR {shariah['purification_charity']:,.0f}")
    s3.metric(
        "Estimated Annual Zakat (2.5%)",
        f"PKR {shariah['zakat_payable']:,.0f}",
        delta="Above Silver Nisab" if shariah["above_nisab"] else "Below Nisab (PKR 0)",
    )

    st.markdown(
        f"""
        <div class="shariah-card">
            <b>How BachatWise Calculates Islamic Compliance:</b><br>
            • <b>Dividend Purification:</b> 1.5% of KMI-30 equity dividends (well below the 5% SECP/AAOIFI non-compliant income ceiling) is flagged for charity.<br>
            • <b>Zakatable Base:</b> 100% of Islamic Money Market & Ijarah Sukuk holdings plus a 40% current-asset proxy on equity ETFs = <b>PKR {shariah['zakatable_assets']:,.0f}</b>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("View Complete Year-by-Year Financial Schedule"):
        st.dataframe(proj_df, use_container_width=True, hide_index=True)
        st.caption(f"Total cumulative advisory fees over {horizon_years} years: PKR {total_fees_paid:,.0f} (0% sales load).")

# ===========================================================================
# TAB 3: ±5% Drift Rebalancing Simulator & Clear Synthetic User Cohort
# ===========================================================================
with tab3:
    st.markdown("### Automated ±5% Drift-Rebalancing Engine")
    st.markdown(
        "Move the market shock sliders below to test how BachatWise monitors portfolio drift against your "
        f"**{profile_name}** target weights and automatically generates Buy/Sell orders whenever any asset drifts beyond **±5.0%**."
    )

    demo_balance = st.number_input("Portfolio Value to Stress-Test (PKR)", min_value=5000, max_value=10000000, value=200000, step=10000)
    sh1, sh2, sh3 = st.columns(3)
    with sh1:
        mm_shock = st.slider("Islamic Money Market Move (%)", min_value=-5, max_value=20, value=6)
    with sh2:
        sukuk_shock = st.slider("Govt. Ijarah Sukuk Move (%)", min_value=-10, max_value=25, value=8)
    with sh3:
        eq_shock = st.slider("KMI-30 Shariah Equity Move (%)", min_value=-35, max_value=50, value=30)

    drift_df, triggered, updated_val, max_drift_pts = simulate_drift_rebalancing(
        demo_balance, weights, mm_shock, sukuk_shock, eq_shock
    )

    if triggered:
        st.warning(
            f"⚡ **Auto-Rebalance Triggered (Max Drift: {max_drift_pts:.1f}% pts > 5.0% threshold):** "
            f"Portfolio grew/moved to **PKR {updated_val:,.0f}**. BachatWise executes the automated Buy/Sell orders below to lock in gains and restore target weights."
        )
    else:
        st.success(
            f"✓ **Within ±5.0% Tolerance Band (Max Drift: {max_drift_pts:.1f}% pts):** "
            f"No unnecessary trading needed. Updated portfolio value is **PKR {updated_val:,.0f}**."
        )

    col_rebal_chart, col_rebal_tbl = st.columns([1.0, 1.25])
    with col_rebal_chart:
        fig_drift = go.Figure()
        fig_drift.add_trace(
            go.Bar(
                name="Target Weight (%)",
                x=drift_df["Asset Class"],
                y=drift_df["Target Weight (%)"],
                marker_color="#94A3B8",
            )
        )
        fig_drift.add_trace(
            go.Bar(
                name="Drifted Weight (%)",
                x=drift_df["Asset Class"],
                y=drift_df["Drifted Weight (%)"],
                marker_color=NAVY_MID if not triggered else GOLD,
            )
        )
        fig_drift.update_layout(
            barmode="group",
            title=dict(text="<b>Target vs. Post-Shock Weights</b>", font=dict(size=14, color=NAVY)),
            yaxis_title="Allocation (%)",
            height=300,
            margin=dict(l=15, r=15, t=45, b=20),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig_drift, use_container_width=True, config={"displayModeBar": False})

    with col_rebal_tbl:
        st.markdown("**Automated Rebalancing Trade Sheet**")
        st.dataframe(drift_df, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown("### 👥 Simulated Pakistani Retail Investor Cohort (Sample Dataset)")
    st.info(
        "**What this sample dataset shows:** To demonstrate how BachatWise serves Pakistan's diverse retail base, "
        "below is a synthetic cohort of **12 realistic investors** across 6 cities (Lahore, Karachi, Islamabad, Faisalabad, Peshawar, Multan) "
        "spanning Salaried workers, Freelancers, and University Students. Use the filters to explore AUM, risk profiles, and Plus adoption."
    )

    df_users = get_synthetic_investor_cohort()

    f1, f2 = st.columns([1.2, 1.0])
    with f1:
        seg_filter = st.multiselect(
            "Filter by Customer Segment",
            options=sorted(df_users["Segment"].unique().tolist()),
            default=sorted(df_users["Segment"].unique().tolist()),
        )
    with f2:
        city_filter = st.multiselect(
            "Filter by City",
            options=sorted(df_users["City"].unique().tolist()),
            default=sorted(df_users["City"].unique().tolist()),
        )

    filtered_users = df_users[
        df_users["Segment"].isin(seg_filter if seg_filter else df_users["Segment"].unique())
        & df_users["City"].isin(city_filter if city_filter else df_users["City"].unique())
    ]

    u1, u2, u3, u4 = st.columns(4)
    u1.metric("Active Sample Users", f"{len(filtered_users)}")
    u2.metric("Combined Cohort AUM", f"PKR {filtered_users['Current Balance (PKR)'].sum():,.0f}")
    u3.metric("Avg. Risk Score", f"{filtered_users['Risk Score'].mean():.1f} / 100" if len(filtered_users) else "N/A")
    plus_rate = (filtered_users["Plus Member"].eq("Yes").mean() * 100) if len(filtered_users) else 0.0
    u4.metric("Plus Subscription Rate", f"{plus_rate:.0f}%")

    if len(filtered_users) > 0:
        cc1, cc2 = st.columns(2)
        with cc1:
            seg_aum = filtered_users.groupby("Segment", as_index=False)["Current Balance (PKR)"].sum()
            fig_seg = px.bar(
                seg_aum,
                x="Segment",
                y="Current Balance (PKR)",
                color="Segment",
                color_discrete_sequence=[NAVY_MID, STEEL, EMERALD],
                title="<b>Total AUM by Investor Segment</b>",
            )
            fig_seg.update_layout(
                height=280,
                showlegend=False,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                yaxis=dict(tickformat=",", gridcolor="#E2E8F0"),
                margin=dict(l=15, r=15, t=45, b=15),
            )
            st.plotly_chart(fig_seg, use_container_width=True, config={"displayModeBar": False})

        with cc2:
            prof_cnt = filtered_users["Assigned Portfolio"].value_counts().reset_index()
            prof_cnt.columns = ["Portfolio", "Users"]
            fig_prof = px.pie(
                prof_cnt,
                names="Portfolio",
                values="Users",
                hole=0.5,
                color_discrete_sequence=[NAVY_MID, STEEL, EMERALD, "#64748B", GOLD],
                title="<b>Portfolio Tier Distribution</b>",
            )
            fig_prof.update_layout(
                height=280,
                paper_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=15, r=15, t=45, b=15),
            )
            st.plotly_chart(fig_prof, use_container_width=True, config={"displayModeBar": False})

    st.dataframe(filtered_users, use_container_width=True, hide_index=True)

    st.download_button(
        label="⬇️ Download Sample Cohort Dataset (CSV)",
        data=df_users.to_csv(index=False).encode("utf-8"),
        file_name="sample_investors.csv",
        mime="text/csv",
    )

# ===========================================================================
# TAB 4: Platform Revenue Model, Unit Economics & Break-Even Simulator
# ===========================================================================
with tab4:
    st.markdown("### BachatWise Business Model, Unit Economics & Break-Even Simulator")
    st.markdown(
        "Default parameters match the **Assignment 3 Year-1 worked example** (10,000 active investors, PKR 75,000 avg. AUM, "
        "0.75% advisory fee, 20% BachatWise Plus at PKR 3,000/yr, and 0.25% partner AMC trail on 60% of AUM). "
        "Adjust sliders to stress-test profitability and scale."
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
        api_cost_per_user = st.number_input("Cloud, NADRA e-KYC & Raast APIs (PKR/User)", min_value=50, max_value=600, value=240, step=20)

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
    e1, e2, e3, e4, e5 = st.columns(5)
    e1.metric("Total Platform AUM", f"PKR {econ['total_aum']/1e6:,.1f}M")
    e2.metric("Annual Revenue", f"PKR {econ['total_revenue']/1e6:,.2f}M", delta=f"PKR {econ['rev_per_user']:,.0f}/user")
    e3.metric("Operating Costs", f"PKR {econ['total_costs']/1e6:,.2f}M", delta=f"PKR {econ['cost_per_user']:,.0f}/user", delta_color="inverse")
    e4.metric("Net EBITDA", f"PKR {econ['ebitda']/1e6:,.2f}M", delta=f"{econ['margin_pct']:.1f}% margin")
    be_label = f"{econ['breakeven_users']:,} users" if econ["breakeven_users"] else "N/A"
    e5.metric("Break-Even Scale", be_label)

    col_pnl_chart, col_be_chart = st.columns(2)

    with col_pnl_chart:
        categories = ["Advisory Fee", "Plus Sub.", "AMC Trail", "Total Revenue", "Total Costs", "Net EBITDA"]
        values_m = [
            econ["advisory_rev"] / 1e6,
            econ["plus_rev"] / 1e6,
            econ["trail_rev"] / 1e6,
            econ["total_revenue"] / 1e6,
            econ["total_costs"] / 1e6,
            econ["ebitda"] / 1e6,
        ]
        bar_colors = [STEEL, STEEL, STEEL, NAVY_MID, "#94A3B8", EMERALD_DARK if econ["ebitda"] >= 0 else CRIMSON]
        fig_pnl = go.Figure(
            data=[
                go.Bar(
                    x=categories,
                    y=values_m,
                    marker_color=bar_colors,
                    text=[f"{v:.2f}M" for v in values_m],
                    textposition="outside",
                )
            ]
        )
        fig_pnl.update_layout(
            title=dict(text="<b>Revenue Streams vs. Costs & EBITDA (PKR M)</b>", font=dict(size=14, color=NAVY)),
            yaxis_title="PKR (Millions)",
            height=360,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(gridcolor="#E2E8F0"),
            margin=dict(l=15, r=15, t=45, b=20),
        )
        st.plotly_chart(fig_pnl, use_container_width=True, config={"displayModeBar": False})

    with col_be_chart:
        scale_users = np.linspace(1000, max(25000, active_users), 25)
        scale_rev = (scale_users * econ["rev_per_user"]) / 1e6
        scale_cost = (fixed_tech_cost + compliance_audit_cost + scale_users * (api_cost_per_user + cac_per_user)) / 1e6

        fig_be = go.Figure()
        fig_be.add_trace(go.Scatter(x=scale_users, y=scale_rev, mode="lines", name="Total Revenue", line=dict(color=EMERALD_DARK, width=3)))
        fig_be.add_trace(go.Scatter(x=scale_users, y=scale_cost, mode="lines", name="Total Costs", line=dict(color=CRIMSON, width=2.5, dash="dash")))
        if econ["breakeven_users"] and econ["breakeven_users"] <= scale_users[-1]:
            be_y = (econ["breakeven_users"] * econ["rev_per_user"]) / 1e6
            fig_be.add_trace(
                go.Scatter(
                    x=[econ["breakeven_users"]],
                    y=[be_y],
                    mode="markers+text",
                    name="Break-Even Point",
                    marker=dict(size=11, color=GOLD),
                    text=[f"Break-Even: {econ['breakeven_users']:,}"],
                    textposition="top left",
                )
            )
        fig_be.update_layout(
            title=dict(text="<b>Operating Leverage & Break-Even Analysis</b>", font=dict(size=14, color=NAVY)),
            xaxis_title="Active Investors",
            yaxis_title="PKR (Millions)",
            hovermode="x unified",
            height=360,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(gridcolor="#E2E8F0"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
            margin=dict(l=15, r=15, t=45, b=20),
        )
        st.plotly_chart(fig_be, use_container_width=True, config={"displayModeBar": False})

    pnl_df = pd.DataFrame([
        {"Line Item": "Advisory Fee Revenue (AUM)", "Per User / Yr (PKR)": round(econ["advisory_rev"] / active_users, 2), "Annual Total (PKR)": f"{econ['advisory_rev']:,.0f}"},
        {"Line Item": f"BachatWise Plus ({econ['plus_subscribers']:,} subscribers)", "Per User / Yr (PKR)": round(econ["plus_rev"] / active_users, 2), "Annual Total (PKR)": f"{econ['plus_rev']:,.0f}"},
        {"Line Item": "Partner AMC Trail Rebate", "Per User / Yr (PKR)": round(econ["trail_rev"] / active_users, 2), "Annual Total (PKR)": f"{econ['trail_rev']:,.0f}"},
        {"Line Item": "TOTAL ANNUAL REVENUE", "Per User / Yr (PKR)": round(econ["rev_per_user"], 2), "Annual Total (PKR)": f"{econ['total_revenue']:,.0f}"},
        {"Line Item": "Engineering, Product & Support (Fixed)", "Per User / Yr (PKR)": -round(fixed_tech_cost / active_users, 2), "Annual Total (PKR)": f"-{fixed_tech_cost:,.0f}"},
        {"Line Item": "Cloud, NADRA e-KYC & Raast APIs", "Per User / Yr (PKR)": -round(econ["api_kyc_cost"] / active_users, 2), "Annual Total (PKR)": f"-{econ['api_kyc_cost']:,.0f}"},
        {"Line Item": "Marketing & Acquisition (CAC)", "Per User / Yr (PKR)": -round(econ["marketing_cost"] / active_users, 2), "Annual Total (PKR)": f"-{econ['marketing_cost']:,.0f}"},
        {"Line Item": "SECP, CDC & Shariah Audit (Fixed)", "Per User / Yr (PKR)": -round(compliance_audit_cost / active_users, 2), "Annual Total (PKR)": f"-{compliance_audit_cost:,.0f}"},
        {"Line Item": "TOTAL OPERATING COSTS", "Per User / Yr (PKR)": -round(econ["cost_per_user"], 2), "Annual Total (PKR)": f"-{econ['total_costs']:,.0f}"},
        {"Line Item": "NET OPERATING PROFIT (EBITDA)", "Per User / Yr (PKR)": round(econ["profit_per_user"], 2), "Annual Total (PKR)": f"{econ['ebitda']:,.0f}"},
    ])
    st.markdown("#### Detailed Annual Unit Economics & P&L Statement")
    st.dataframe(pnl_df, use_container_width=True, hide_index=True)

st.divider()
st.caption(
    "BachatWise Educational Prototype  |  Financial Innovation and Technology (Assignment 4)  |  "
    "Built with Streamlit & Plotly • Simulated data for academic evaluation only."
)
