"""
BachatWise — Shariah-Compliant Robo-Advisory Prototype (Assignment 4)
Course: Financial Innovation and Technology
Primary Fintech Model: Robo-Advisory and Wealth Tech

Clean, modern Streamlit UI using native theming, bordered cards,
explainable risk visualizations, one-click rebalancing scenarios,
a formula-consistent 12-user cohort, and interactive business economics.
"""

import html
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
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Minimal CSS for layout spacing & top banner only — theme handled by config.toml
st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 2.2rem;
        max-width: 1280px;
    }
    .bw-banner {
        background: linear-gradient(120deg, #0F2544 0%, #1B365D 55%, #0F766E 100%);
        color: #FFFFFF;
        border-radius: 14px;
        padding: 1.25rem 1.6rem;
        margin-bottom: 1.1rem;
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
    }
    .bw-banner-title {
        font-size: 1.55rem;
        font-weight: 700;
        margin: 0;
        color: #FFFFFF;
        letter-spacing: -0.3px;
    }
    .bw-banner-sub {
        font-size: 0.9rem;
        color: #E2E8F0;
        margin: 0.25rem 0 0 0;
    }
    .bw-pill-group {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
    }
    .bw-pill {
        background: rgba(255, 255, 255, 0.14);
        border: 1px solid rgba(255, 255, 255, 0.28);
        color: #FFFFFF;
        padding: 0.35rem 0.8rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
    }
    .bw-caption-card {
        background: #F0FDF4;
        border: 1px solid #BBF7D0;
        border-left: 4px solid #0F766E;
        color: #0F172A;
        border-radius: 10px;
        padding: 0.85rem 1rem;
        font-size: 0.88rem;
        line-height: 1.5;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Marcellus&display=swap');
.stApp {background:radial-gradient(1100px 500px at 85% -5%,#12503C 0,transparent 60%),radial-gradient(800px 400px at 0% 20%,#2E2610 0,transparent 55%),#061410;}
[data-testid="stHeader"] {background:transparent;}
.block-container h3,.block-container h4,.brand,.big {font-family:'Marcellus',Georgia,serif !important;}
.hero {display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:2rem;padding:2.4rem 2.6rem;margin-bottom:1.4rem;border-radius:26px;border:1px solid #E0B85C;background:repeating-linear-gradient(45deg,transparent 0 26px,rgba(224,184,92,.07) 26px 27px),repeating-linear-gradient(-45deg,transparent 0 26px,rgba(224,184,92,.07) 26px 27px),linear-gradient(120deg,#082219,#0F3B2C);box-shadow:0 0 50px rgba(224,184,92,.18),0 24px 50px rgba(0,0,0,.45);}
.brand {font-size:1.25rem;color:#E0B85C;}
.who {color:#C7DAD2;margin-top:.3rem;}
.big {font-size:clamp(2.6rem,6vw,4.8rem);line-height:1.15;background:linear-gradient(100deg,#C99B3F,#FFF0BE,#C99B3F);background-size:200% auto;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 5s linear infinite;}
@keyframes shine {to {background-position:-200% center;}}
@media (prefers-reduced-motion:reduce) {.big {animation:none;}}
.chips,.key {display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem;}
.chips span {padding:.4rem .9rem;border-radius:99px;border:1px solid rgba(224,184,92,.6);background:rgba(224,184,92,.12);color:#F7E6B5;font-size:.82rem;font-weight:600;}
.side {display:flex;flex-direction:column;align-items:center;margin:0 auto;}
.ring {width:190px;height:190px;border-radius:50%;display:grid;place-items:center;box-shadow:0 0 40px rgba(47,191,143,.35);}
.ring div {width:132px;height:132px;border-radius:50%;background:#082219;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#C7DAD2;}
.ring b {font-size:2rem;color:#F7E6B5;}
.key {font-size:.8rem;justify-content:center;}
[data-testid="stMetric"] {background:linear-gradient(160deg,#133A2D,#0A1F18);border:1px solid rgba(224,184,92,.45) !important;border-top:3px solid #E0B85C !important;border-radius:16px;box-shadow:0 10px 26px rgba(0,0,0,.4);}
[data-testid="stMetricValue"] {color:#F7E6B5;font-size:1.5rem;}
[role="tablist"] {gap:.5rem;background:#0B201A;padding:.45rem;border-radius:16px;border:1px solid #25503F;}
[role="tab"] {flex:1;justify-content:center;padding:.6rem 1rem;border-radius:12px;}
[role="tab"][aria-selected="true"] {background:linear-gradient(120deg,#C99B3F,#F3DB95);}
[role="tab"][aria-selected="true"] p {color:#0A1F18;font-weight:700;}
[data-baseweb="tab-highlight"],[data-baseweb="tab-border"] {display:none;}
.bw-caption-card {background:#0E2A21;border-color:#25503F;border-left:5px solid #E0B85C;color:#E9F2EE;}
</style>""", unsafe_allow_html=True)

# Color Palette
NAVY = "#F3DFA2"
NAVY_MID = "#E0B85C"
TEAL = "#7FE3C4"
TEAL_LIGHT = "#14B8A6"
BLUE = "#2FBF8F"
SLATE = "#6E8A80"
TEXT_DARK = "#E9F2EE"
TEXT_MUTED = "#9DB5AC"
GRID_COLOR = "#1E4036"
AMBER = "#D97706"
CRIMSON = "#DC2626"

# ---------------------------------------------------------------------------
# Core Constants (Aligned with Assignment 3)
# ---------------------------------------------------------------------------
ASSET_ASSUMPTIONS = {
    "Islamic Money Market Funds": {
        "short": "Money Market",
        "expected_return": 0.120,
        "volatility": 0.015,
        "dividend_yield": 0.000,
        "role": "Daily halal liquidity & capital safety",
        "color": SLATE,
    },
    "Govt. Ijarah Sukuk": {
        "short": "Ijarah Sukuk",
        "expected_return": 0.130,
        "volatility": 0.035,
        "dividend_yield": 0.000,
        "role": "Sovereign-backed Shariah fixed income",
        "color": BLUE,
    },
    "KMI-30 Shariah Equity ETFs": {
        "short": "KMI-30 Equity",
        "expected_return": 0.180,
        "volatility": 0.200,
        "dividend_yield": 0.065,
        "role": "Long-term PSX Shariah growth",
        "color": NAVY_MID,
    },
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
DRIFT_THRESHOLD = 0.05       # ±5 percentage points triggers auto-rebalancing
PURIFICATION_RATIO = 0.015   # 1.5% charity purification on equity dividends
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

# Every preset label matches the exact tier returned by compute_risk_score_breakdown()
DEMO_PRESETS = {
    "Custom (Edit Manually)": None,
    "Usman — Cautious (Conservative)": {
        "investor_name": "Usman Qureshi",
        "age": 45,
        "income_type": "Salaried (Fixed Monthly Income)",
        "goal_name": "Emergency Fund",
        "horizon_years": 1,
        "initial_deposit": 100000,
        "monthly_contribution": 20000,
        "avg_remittance": 120000,
        "auto_save_pct": 15,
        "drawdown_reaction": "Withdraw everything immediately to avoid losses",
        "knowledge_level": "Beginner (First-time investor)",
    },
    "Ayesha — Steady Saver (Balanced)": {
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
    "Zainab — Student Investor (Growth)": {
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
    "Bilal — Senior Engineer (Growth)": {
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
    "Hamza — Freelancer (Aggressive Growth)": {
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
}

SCENARIO_PRESETS = {
    "Calm Market": (4, 5, 6),
    "KMI-30 Rally (+30%)": (1, 2, 30),
    "Market Drop (-25%)": (5, 3, -25),
}

DEFAULT_STATE = {
    "demo_preset": "Ayesha — Steady Saver (Balanced)",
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
}

for _k, _v in DEFAULT_STATE.items():
    st.session_state[_k] = st.session_state.get(_k, _v)


def apply_demo_preset() -> None:
    preset = DEMO_PRESETS.get(st.session_state.get("demo_preset", "Custom (Edit Manually)"))
    if preset:
        for k, v in preset.items():
            st.session_state[k] = v


# ---------------------------------------------------------------------------
# Financial & Shariah Engines
# ---------------------------------------------------------------------------
def compute_risk_score_breakdown(
    age: int,
    horizon_years: int,
    income_stability: str,
    drawdown_reaction: str,
    knowledge_level: str,
) -> tuple:
    """Return total risk score (1-100) and factor-by-factor point breakdown."""
    age_pts = 20 if age <= 24 else (16 if age <= 30 else (11 if age <= 40 else 6))
    horizon_pts = (
        30 if horizon_years >= 8 else (
            24 if horizon_years >= 5 else (
                16 if horizon_years >= 3 else (
                    10 if horizon_years >= 2 else 4
                )
            )
        )
    )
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

    factors = [
        {"Factor": "Time Horizon", "Points": horizon_pts, "Max": 30},
        {"Factor": "Market Drop Reaction", "Points": drawdown_map.get(drawdown_reaction, 12), "Max": 25},
        {"Factor": "Age Group", "Points": age_pts, "Max": 20},
        {"Factor": "Income Stability", "Points": stability_map.get(income_stability, 10), "Max": 15},
        {"Factor": "Investing Knowledge", "Points": knowledge_map.get(knowledge_level, 4), "Max": 10},
    ]
    total = int(np.clip(sum(f["Points"] for f in factors), 1, 100))
    return total, pd.DataFrame(factors)


def select_portfolio(risk_score: int, horizon_years: int = 99) -> tuple:
    if horizon_years < 2:
        return "Conservative", MODEL_PORTFOLIOS["Conservative"]
    for name, cfg in MODEL_PORTFOLIOS.items():
        low, high = cfg["score_range"]
        if low <= risk_score <= high:
            return name, cfg
    return "Balanced", MODEL_PORTFOLIOS["Balanced"]


def portfolio_expected_metrics(weights: dict) -> tuple:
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
    monthly_gross = (1.0 + gross_annual_return) ** (1 / 12) - 1
    monthly_fee_rate = advisory_fee / 12.0

    balance = float(initial_deposit)
    total_contributed = float(initial_deposit)
    cumulative_fees = 0.0

    rows = [{
        "Year": 0,
        "Total Contributed": round(total_contributed, 0),
        "BachatWise Net Value": round(balance, 0),
        "Idle Cash (0% Return)": round(total_contributed, 0),
        "Inflation-Adjusted Value": round(balance, 0),
        "Cumulative Fees": 0.0,
    }]

    for yr in range(1, years + 1):
        for _ in range(12):
            balance += float(monthly_contribution)
            total_contributed += float(monthly_contribution)
            balance *= (1.0 + monthly_gross)
            fee_month = balance * monthly_fee_rate
            balance -= fee_month
            cumulative_fees += fee_month

        real_value = balance / ((1.0 + inflation_rate) ** yr)
        rows.append({
            "Year": yr,
            "Total Contributed": round(total_contributed, 0),
            "BachatWise Net Value": round(balance, 0),
            "Idle Cash (0% Return)": round(total_contributed, 0),
            "Inflation-Adjusted Value": round(real_value, 0),
            "Cumulative Fees": round(cumulative_fees, 0),
        })

    return pd.DataFrame(rows)


def calculate_shariah_obligations(portfolio_value: float, weights: dict, nisab_pkr: float) -> dict:
    equity_value = portfolio_value * weights["KMI-30 Shariah Equity ETFs"]
    annual_dividends = equity_value * ASSET_ASSUMPTIONS["KMI-30 Shariah Equity ETFs"]["dividend_yield"]
    purification_charity = annual_dividends * PURIFICATION_RATIO

    zakatable_assets = (
        portfolio_value * weights["Islamic Money Market Funds"]
        + portfolio_value * weights["Govt. Ijarah Sukuk"]
        + equity_value * 0.40
    )
    zakat_payable = zakatable_assets * ZAKAT_RATE if zakatable_assets >= nisab_pkr else 0.0
    return {
        "equity_value": equity_value,
        "annual_dividends": annual_dividends,
        "purification_charity": purification_charity,
        "zakatable_assets": zakatable_assets,
        "zakat_payable": zakat_payable,
        "above_nisab": zakatable_assets >= nisab_pkr,
    }


def simulate_drift_rebalancing(
    portfolio_value: float,
    target_weights: dict,
    mm_shock_pct: float,
    sukuk_shock_pct: float,
    equity_shock_pct: float,
) -> tuple:
    shocks = {
        "Islamic Money Market Funds": mm_shock_pct / 100.0,
        "Govt. Ijarah Sukuk": sukuk_shock_pct / 100.0,
        "KMI-30 Shariah Equity ETFs": equity_shock_pct / 100.0,
    }
    drifted_values = {
        a: portfolio_value * target_weights[a] * (1.0 + shocks[a])
        for a in target_weights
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
            "Asset Class": ASSET_ASSUMPTIONS[asset]["short"],
            "Full Name": asset,
            "Target Weight (%)": round(t_w * 100, 1),
            "Drifted Weight (%)": round(d_w * 100, 1),
            "Drift (% pts)": round(drift * 100, 1),
            "Current Value (PKR)": round(drifted_values[asset], 0),
            "Trade Amount (PKR)": round(trade_pkr, 0),
            "Action": "Buy" if trade_pkr > 100 else ("Sell" if trade_pkr < -100 else "Hold"),
        })

    df = pd.DataFrame(records)
    triggered = max_abs_drift > DRIFT_THRESHOLD
    if not triggered:
        df["Trade Amount (PKR)"] = 0
        df["Action"] = "Hold"
    return df, triggered, new_total, max_abs_drift * 100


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
    }


@st.cache_data
def get_synthetic_investor_cohort() -> pd.DataFrame:
    """12 synthetic Pakistani investors scored dynamically by the actual app engine."""
    raw_users = [
        ("BW-1001", "Usman Qureshi", "Karachi", 45, "Salaried", "Salaried (Fixed Monthly Income)", "Emergency Fund", 1, "Withdraw everything immediately to avoid losses", "Beginner (First-time investor)", 100000, 20000, 260000, "No"),
        ("BW-1002", "Sana Javed", "Multan", 31, "Salaried", "Salaried (Fixed Monthly Income)", "Emergency Fund", 1, "Pause deposits and wait until the market recovers", "Beginner (First-time investor)", 15000, 10000, 88000, "No"),
        ("BW-1003", "Ayesha Siddiqui", "Lahore", 27, "Salaried", "Salaried (Fixed Monthly Income)", "Emergency Fund", 2, "Pause deposits and wait until the market recovers", "Beginner (First-time investor)", 25000, 15000, 115000, "Yes"),
        ("BW-1004", "Fariha Sheikh", "Rawalpindi", 36, "Freelancer", "Freelancer (Variable Remittances)", "Home Down Payment", 5, "Pause deposits and wait until the market recovers", "Beginner (First-time investor)", 50000, 20000, 192000, "No"),
        ("BW-1005", "Saadullah Khan", "Peshawar", 22, "Student", "University Student (Part-Time / Allowance)", "Higher Education", 3, "Pause deposits and wait until the market recovers", "Beginner (First-time investor)", 3000, 4000, 29000, "No"),
        ("BW-1006", "Mariam Farooq", "Islamabad", 31, "Salaried", "Salaried (Fixed Monthly Income)", "Home Down Payment", 5, "Pause deposits and wait until the market recovers", "Intermediate (Know mutual funds / Sukuk)", 80000, 25000, 235000, "Yes"),
        ("BW-1007", "Zainab Malik", "Karachi", 21, "Student", "University Student (Part-Time / Allowance)", "Higher Education", 4, "Stay invested and continue regular Raast deposits", "Intermediate (Know mutual funds / Sukuk)", 5000, 5000, 42000, "No"),
        ("BW-1008", "Hira Nawaz", "Faisalabad", 28, "Freelancer", "Freelancer (Variable Remittances)", "Long-Term Halal Wealth", 7, "Stay invested and continue regular Raast deposits", "Intermediate (Know mutual funds / Sukuk)", 20000, 18000, 164000, "Yes"),
        ("BW-1009", "Bilal Ahmed", "Lahore", 34, "Salaried", "Salaried (Fixed Monthly Income)", "Home Down Payment", 7, "Stay invested and continue regular Raast deposits", "Experienced (Familiar with PSX / ETFs)", 150000, 40000, 410000, "Yes"),
        ("BW-1010", "Hassan Raza", "Karachi", 20, "Student", "University Student (Part-Time / Allowance)", "Long-Term Halal Wealth", 6, "Stay invested and continue regular Raast deposits", "Intermediate (Know mutual funds / Sukuk)", 2000, 3500, 24000, "No"),
        ("BW-1011", "Daniyal Raza", "Lahore", 24, "Freelancer", "Freelancer (Variable Remittances)", "Long-Term Halal Wealth", 10, "Invest extra cash to buy KMI-30 ETFs at lower prices", "Intermediate (Know mutual funds / Sukuk)", 40000, 30000, 285000, "Yes"),
        ("BW-1012", "Hamza Tariq", "Islamabad", 23, "Freelancer", "Freelancer (Variable Remittances)", "Long-Term Halal Wealth", 10, "Invest extra cash to buy KMI-30 ETFs at lower prices", "Experienced (Familiar with PSX / ETFs)", 30000, 24000, 195000, "Yes"),
    ]

    rows = []
    for uid, name, city, age_u, seg, inc_key, goal, horizon, drawdown, know, init_pkr, mo_pkr, bal_pkr, plus in raw_users:
        score, _ = compute_risk_score_breakdown(age_u, horizon, inc_key, drawdown, know)
        tier, _ = select_portfolio(score, horizon)
        rows.append({
            "ID": uid,
            "Name": name,
            "City": city,
            "Age": age_u,
            "Segment": seg,
            "Goal": goal,
            "Horizon (Yrs)": horizon,
            "Risk Score": score,
            "Portfolio Tier": tier,
            "Initial (PKR)": init_pkr,
            "Monthly (PKR)": mo_pkr,
            "Current Balance (PKR)": bal_pkr,
            "Plus Member": plus,
        })
    return pd.DataFrame(rows)


def apply_clean_layout(fig: go.Figure, height: int = 330, title: str = "") -> go.Figure:
    """Apply consistent, crisp typography and whitespace to every Plotly figure."""
    fig.update_layout(
        title=dict(text=f"<b>{title}</b>", x=0.0, font=dict(size=14.5, color=NAVY)) if title else None,
        height=height,
        font=dict(family="sans-serif", color=TEXT_DARK, size=12),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", template="plotly_dark",
        margin=dict(l=16, r=16, t=48 if title else 24, b=24),
    )
    return fig


# ---------------------------------------------------------------------------
# Sidebar: Simple 3-Step Control Panel
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### BachatWise Setup")
    st.caption("Update any field to recalculate all tabs live.")

    st.selectbox(
        "1. Try a Demo Profile",
        options=list(DEMO_PRESETS.keys()),
        key="demo_preset",
        on_change=apply_demo_preset,
        help="Instantly loads a sample Pakistani investor whose label matches the exact algorithm score.",
    )

    st.divider()
    st.markdown("**2. Investor Details**")
    investor_name = st.text_input("Display Name", max_chars=40, key="investor_name")
    age = st.slider("Age (Years)", min_value=18, max_value=55, key="age")
    income_type = st.selectbox("Income Pattern", INCOME_OPTIONS, key="income_type")
    goal_name = st.selectbox("Financial Goal", GOAL_OPTIONS, key="goal_name")
    horizon_years = st.slider("Time Horizon (Years)", min_value=1, max_value=20, key="horizon_years")

    st.divider()
    st.markdown("**3. Monthly Plan (SBP Raast)**")
    initial_deposit = st.number_input(
        "Initial Deposit (PKR)",
        min_value=1000,
        max_value=5_000_000,
        step=1000,
        key="initial_deposit",
    )

    if income_type == "Freelancer (Variable Remittances)":
        avg_remittance = st.number_input(
            "Avg. Monthly Payout (PKR)",
            min_value=10000,
            max_value=1_500_000,
            step=5000,
            key="avg_remittance",
        )
        auto_save_pct = st.slider("Auto-Save Rule (%)", min_value=5, max_value=50, key="auto_save_pct")
        monthly_contribution = int(round(avg_remittance * (auto_save_pct / 100.0)))
        st.info(f"Auto-saves **PKR {monthly_contribution:,.0f} / month**")
    else:
        monthly_contribution = st.number_input(
            "Monthly Contribution (PKR)",
            min_value=1000,
            max_value=500_000,
            step=1000,
            key="monthly_contribution",
        )

    st.divider()
    st.caption(
        "Academic prototype for *Financial Innovation & Technology* (Assignment 4). "
        "Simulated data only — not financial, tax, or Shariah legal advice."
    )

# Compute live profile right away so top banner stays synced on every tab
risk_score, factor_df = compute_risk_score_breakdown(
    age,
    horizon_years,
    income_type,
    st.session_state["drawdown_reaction"],
    st.session_state["knowledge_level"],
)
profile_name, portfolio_cfg = select_portfolio(risk_score, horizon_years)
weights = portfolio_cfg["weights"]
gross_return, est_volatility = portfolio_expected_metrics(weights)
net_return = gross_return - ADVISORY_FEE_RATE

# ---------------------------------------------------------------------------
# Minimal Top Summary Banner (Always Shows Active Profile)
# ---------------------------------------------------------------------------
display_name = html.escape(investor_name.strip() or "Investor")
_end = simulate_wealth_projection(initial_deposit, monthly_contribution, horizon_years, gross_return, ADVISORY_FEE_RATE, 0.09).iloc[-1]
_eq = weights["KMI-30 Shariah Equity ETFs"] * 100
_sk = weights["Govt. Ijarah Sukuk"] * 100
_mm = weights["Islamic Money Market Funds"] * 100
_yrs = "year" if horizon_years == 1 else "years"
st.markdown(
    f'<div class="hero"><div><div class="brand">BachatWise Islamic Robo-Advisor</div>'
    f'<div class="who">{display_name}, your {goal_name} plan could reach</div>'
    f'<div class="big">PKR {_end["BachatWise Net Value"]:,.0f}</div>'
    f'<div class="who">in {horizon_years} {_yrs}, from PKR {_end["Total Contributed"]:,.0f} saved (estimate, not guaranteed)</div>'
    f'<div class="chips"><span>{profile_name}</span><span>Risk score {risk_score}/100</span><span>{net_return*100:.2f}% expected net a year</span><span>Shariah-screened</span></div></div>'
    f'<div class="side"><div class="ring" style="background:conic-gradient(#E0B85C 0 {_eq}%,#2FBF8F 0 {_eq+_sk}%,#6E8A80 0)"><div><b>{_eq:.0f}%</b>equity</div></div>'
    f'<div class="key"><span style="color:#E0B85C">● Equity {_eq:.0f}%</span><span style="color:#2FBF8F">● Sukuk {_sk:.0f}%</span><span style="color:#9DB5AC">● Money market {_mm:.0f}%</span></div></div></div>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Four Clean Navigation Tabs
# ---------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "Risk & Portfolio",
    "Wealth & Zakat",
    "Rebalance & Users",
    "Business Model",
])

# ===========================================================================
# TAB 1: Risk Assessment, Frontier & Explainable Breakdown
# ===========================================================================
with tab1:
    with st.container(border=True):
        st.markdown("#### Quick Behavioral Risk Check")
        q1, q2 = st.columns(2)
        with q1:
            st.radio(
                "If Pakistan's KMI-30 Shariah index drops 15% in one month, what would you do?",
                DRAWDOWN_OPTIONS,
                key="drawdown_reaction",
            )
        with q2:
            st.radio(
                "How familiar are you with mutual funds, Sukuk, and PSX ETFs?",
                KNOWLEDGE_OPTIONS,
                key="knowledge_level",
            )

    # Recompute immediately in case user clicked a radio button on this run
    risk_score, factor_df = compute_risk_score_breakdown(
        age, horizon_years, income_type, st.session_state["drawdown_reaction"], st.session_state["knowledge_level"]
    )
    profile_name, portfolio_cfg = select_portfolio(risk_score, horizon_years)
    weights = portfolio_cfg["weights"]
    gross_return, est_volatility = portfolio_expected_metrics(weights)
    net_return = gross_return - ADVISORY_FEE_RATE

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Risk Score", f"{risk_score} / 100", border=True)
    k2.metric("Assigned Portfolio", profile_name, border=True)
    k3.metric("Expected Net Return", f"{net_return*100:.2f}% / yr", delta=f"-{ADVISORY_FEE_RATE*100:.2f}% fee", border=True)
    k4.metric("Est. Risk (Volatility)", f"{est_volatility*100:.2f}% / yr", border=True)

    st.markdown(
        f'<div class="bw-caption-card"><b>Strategy for {display_name} ({goal_name}):</b> {portfolio_cfg["summary"]}</div>',
        unsafe_allow_html=True,
    )
    st.write("")

    # Row 1: Risk Gauge + Risk vs Return Frontier
    r1_left, r1_right = st.columns(2)

    with r1_left:
        with st.container(border=True):
            fig_gauge = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=risk_score,
                    number={"suffix": " / 100", "font": {"size": 30, "color": NAVY}},
                    gauge={
                        "axis": {"range": [0, 100], "tickvals": [0, 20, 40, 60, 80, 100], "tickcolor": TEXT_MUTED},
                        "bar": {"color": NAVY_MID, "thickness": 0.28},
                        "bgcolor": "rgba(0,0,0,0)",
                        "borderwidth": 1,
                        "bordercolor": GRID_COLOR,
                        "steps": [
                            {"range": [0, 20], "color": "#14332A"},
                            {"range": [20, 40], "color": "#1A4536"},
                            {"range": [40, 60], "color": "#205743"},
                            {"range": [60, 80], "color": "#2A7257"},
                            {"range": [80, 100], "color": "#349070"},
                        ],
                        "threshold": {
                            "line": {"color": AMBER, "width": 3},
                            "thickness": 0.85,
                            "value": risk_score,
                        },
                    },
                )
            )
            apply_clean_layout(fig_gauge, height=310, title=f"Risk Score Meter — {profile_name}")
            fig_gauge.update_layout(margin=dict(l=28, r=28, t=55, b=16))
            st.plotly_chart(fig_gauge, theme=None, width="stretch", config={"displayModeBar": False})

    with r1_right:
        with st.container(border=True):
            frontier_rows = []
            for idx, (pname, pcfg) in enumerate(MODEL_PORTFOLIOS.items()):
                g_ret, vol = portfolio_expected_metrics(pcfg["weights"])
                frontier_rows.append({
                    "Portfolio": pname,
                    "Volatility": round(vol * 100, 2),
                    "Net Return": round((g_ret - ADVISORY_FEE_RATE) * 100, 2),
                    "Active": pname == profile_name,
                    "Pos": "top center" if idx % 2 == 0 else "bottom center",
                })
            frontier_df = pd.DataFrame(frontier_rows)
            other_df = frontier_df[~frontier_df["Active"]]
            active_df = frontier_df[frontier_df["Active"]]

            fig_frontier = go.Figure()
            fig_frontier.add_trace(
                go.Scatter(
                    x=frontier_df["Volatility"],
                    y=frontier_df["Net Return"],
                    mode="lines",
                    line=dict(color=SLATE, width=2, dash="dash"),
                    hoverinfo="skip",
                    showlegend=False,
                )
            )
            fig_frontier.add_trace(
                go.Scatter(
                    x=other_df["Volatility"],
                    y=other_df["Net Return"],
                    mode="markers+text",
                    name="Other Tiers",
                    marker=dict(size=11, color=BLUE, line=dict(color="#FFFFFF", width=2)),
                    text=other_df["Portfolio"].str.replace("Moderately Conservative", "Mod. Cons."),
                    textposition=other_df["Pos"],
                    textfont=dict(size=10.5, color=TEXT_MUTED),
                    hovertemplate="<b>%{text}</b><br>Risk (Vol): %{x:.2f}%<br>Net Return: %{y:.2f}%<extra></extra>",
                )
            )
            fig_frontier.add_trace(
                go.Scatter(
                    x=active_df["Volatility"],
                    y=active_df["Net Return"],
                    mode="markers+text",
                    name="Your Portfolio",
                    marker=dict(size=19, color=TEAL, symbol="star", line=dict(color="#FFFFFF", width=1.5)),
                    text=["YOUR TIER"],
                    textposition="top center",
                    textfont=dict(size=11, color=TEAL),
                    hovertemplate=f"<b>{profile_name} (Selected)</b><br>Risk (Vol): %{{x:.2f}}%<br>Net Return: %{{y:.2f}}%<extra></extra>",
                )
            )
            apply_clean_layout(fig_frontier, height=310, title="Risk vs. Return Frontier (All 5 Portfolios)")
            fig_frontier.update_xaxes(title="Estimated Risk — Annual Volatility (%)", gridcolor=GRID_COLOR, zeroline=False)
            fig_frontier.update_yaxes(title="Expected Net Return (%)", gridcolor=GRID_COLOR, range=[10.5, 16.5])
            fig_frontier.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1))
            st.plotly_chart(fig_frontier, theme=None, width="stretch", config={"displayModeBar": False})

    # Row 2: Explainable Score Breakdown + Donut Allocation
    r2_left, r2_right = st.columns(2)

    with r2_left:
        with st.container(border=True):
            plot_factors = factor_df.sort_values("Points", ascending=True).copy()
            plot_factors["Label"] = plot_factors.apply(lambda r: f"{int(r['Points'])} / {int(r['Max'])} pts", axis=1)
            fig_factors = go.Figure()
            fig_factors.add_trace(
                go.Bar(
                    y=plot_factors["Factor"],
                    x=plot_factors["Max"],
                    orientation="h",
                    name="Max Possible",
                    marker_color="#17362D",
                    hoverinfo="skip",
                )
            )
            fig_factors.add_trace(
                go.Bar(
                    y=plot_factors["Factor"],
                    x=plot_factors["Points"],
                    orientation="h",
                    name="Your Points",
                    marker_color=NAVY_MID,
                    text=plot_factors["Label"],
                    textposition="outside",
                    hovertemplate="<b>%{y}</b>: %{x} pts<extra></extra>",
                )
            )
            apply_clean_layout(fig_factors, height=295, title="How Your Risk Score Was Calculated")
            fig_factors.update_layout(barmode="overlay", showlegend=False)
            fig_factors.update_xaxes(range=[0, 36], gridcolor=GRID_COLOR, title="Score Points (Total = 100 max)")
            fig_factors.update_yaxes(title="")
            st.plotly_chart(fig_factors, theme=None, width="stretch", config={"displayModeBar": False})

    with r2_right:
        with st.container(border=True):
            assets = list(weights.keys())
            fig_donut = go.Figure(
                data=[
                    go.Pie(
                        labels=[ASSET_ASSUMPTIONS[a]["short"] for a in assets],
                        values=[weights[a] * 100 for a in assets],
                        hole=0.60,
                        marker=dict(
                            colors=[ASSET_ASSUMPTIONS[a]["color"] for a in assets],
                            line=dict(color="#0A1F18", width=2.5),
                        ),
                        textinfo="percent",
                        hovertemplate="<b>%{label}</b><br>Target Weight: %{value:.0f}%<extra></extra>",
                    )
                ]
            )
            apply_clean_layout(fig_donut, height=295, title=f"Halal Asset Allocation ({profile_name})")
            fig_donut.update_layout(
                legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
                annotations=[
                    dict(
                        text=f"<b>{net_return*100:.1f}%</b><br><span style='font-size:11px;color:#475569'>Net p.a.</span>",
                        x=0.5, y=0.5, font_size=16, showarrow=False, font_color=NAVY,
                    )
                ],
            )
            st.plotly_chart(fig_donut, theme=None, width="stretch", config={"displayModeBar": False})

    # Clean deployment table
    with st.container(border=True):
        st.markdown("#### Your Initial & Monthly Raast Split")
        alloc_df = pd.DataFrame([
            {
                "Asset Class": a,
                "Role": ASSET_ASSUMPTIONS[a]["role"],
                "Weight (%)": weights[a] * 100,
                "Initial Deposit": round(initial_deposit * weights[a]),
                "Monthly Sweep": round(monthly_contribution * weights[a]),
                "Expected Yield (%)": ASSET_ASSUMPTIONS[a]["expected_return"] * 100,
            }
            for a in assets
        ])
        st.dataframe(
            alloc_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Weight (%)": st.column_config.ProgressColumn("Target Weight", min_value=0, max_value=100, format="%.0f%%"),
                "Initial Deposit": st.column_config.NumberColumn("Initial Deposit", format="PKR %,d"),
                "Monthly Sweep": st.column_config.NumberColumn("Monthly Deposit", format="PKR %,d"),
                "Expected Yield (%)": st.column_config.NumberColumn("Gross Yield", format="%.1f%%"),
            },
        )

    with st.expander("Compare All 5 BachatWise Shariah Model Portfolios"):
        compare_rows = []
        for pname, pcfg in MODEL_PORTFOLIOS.items():
            g_ret, vol = portfolio_expected_metrics(pcfg["weights"])
            compare_rows.append({
                "Portfolio Tier": pname,
                "Score Range": f"{pcfg['score_range'][0]}–{pcfg['score_range'][1]}",
                "Money Market": pcfg["weights"]["Islamic Money Market Funds"] * 100,
                "Ijarah Sukuk": pcfg["weights"]["Govt. Ijarah Sukuk"] * 100,
                "KMI-30 Equity": pcfg["weights"]["KMI-30 Shariah Equity ETFs"] * 100,
                "Net Return (%)": (g_ret - ADVISORY_FEE_RATE) * 100,
                "Est. Volatility (%)": vol * 100,
            })
        st.dataframe(
            pd.DataFrame(compare_rows),
            width="stretch",
            hide_index=True,
            column_config={
                "Money Market": st.column_config.NumberColumn(format="%.0f%%"),
                "Ijarah Sukuk": st.column_config.NumberColumn(format="%.0f%%"),
                "KMI-30 Equity": st.column_config.NumberColumn(format="%.0f%%"),
                "Net Return (%)": st.column_config.NumberColumn(format="%.2f%%"),
                "Est. Volatility (%)": st.column_config.NumberColumn(format="%.2f%%"),
            },
        )
        st.caption("Scoring note: With the Assignment 3 point weights, the lowest possible score is 24 (Moderately Conservative tier). A horizon under 2 years is always Conservative.")

# ===========================================================================
# TAB 2: Wealth Projection & Shariah Compliance
# ===========================================================================
with tab2:
    with st.container(border=True):
        c1, c2 = st.columns(2)
        with c1:
            inflation_pct = st.slider("Expected Annual Inflation in Pakistan (%)", 4.0, 20.0, 9.0, 0.5)
        with c2:
            nisab_pkr = st.number_input("Silver Nisab Threshold (PKR)", 50000, 1_000_000, 503529, 10000)

    proj_df = simulate_wealth_projection(
        initial_deposit=initial_deposit,
        monthly_contribution=monthly_contribution,
        years=horizon_years,
        gross_annual_return=gross_return,
        advisory_fee=ADVISORY_FEE_RATE,
        inflation_rate=inflation_pct / 100.0,
    )

    final_row = proj_df.iloc[-1]
    final_value = final_row["BachatWise Net Value"]
    total_contributed = final_row["Total Contributed"]
    total_profit = final_value - total_contributed
    total_fees = final_row["Cumulative Fees"]
    gain_pct = (total_profit / total_contributed * 100.0) if total_contributed > 0 else 0.0

    w1, w2, w3, w4 = st.columns(4)
    w1.metric(f"Projected Value (Year {horizon_years})", f"PKR {final_value:,.0f}", border=True)
    w2.metric("Total Cash Contributed", f"PKR {total_contributed:,.0f}", border=True)
    w3.metric("Estimated Halal Profit", f"PKR {total_profit:,.0f}", delta=f"+{gain_pct:.1f}% gain", border=True)
    w4.metric("Inflation-Adjusted Value", f"PKR {final_row['Inflation-Adjusted Value']:,.0f}", border=True)

    with st.container(border=True):
        fig_growth = go.Figure()
        fig_growth.add_trace(
            go.Scatter(
                x=proj_df["Year"],
                y=proj_df["BachatWise Net Value"],
                mode="lines+markers",
                name="BachatWise Portfolio (Net of 0.75% Fee)",
                line=dict(color=NAVY_MID, width=3),
                fill="tozeroy",
                fillcolor="rgba(15, 118, 110, 0.10)",
                hovertemplate="Year %{x}<br><b>BachatWise Net:</b> PKR %{y:,.0f}<extra></extra>",
            )
        )
        fig_growth.add_trace(
            go.Scatter(
                x=proj_df["Year"],
                y=proj_df["Inflation-Adjusted Value"],
                mode="lines+markers",
                name=f"Real Value ({inflation_pct:.1f}% Inflation)",
                line=dict(color=TEAL, width=2.4, dash="dot"),
                hovertemplate="Year %{x}<br><b>Real Value:</b> PKR %{y:,.0f}<extra></extra>",
            )
        )
        fig_growth.add_trace(
            go.Scatter(
                x=proj_df["Year"],
                y=proj_df["Idle Cash (0% Return)"],
                mode="lines",
                name="Idle Bank Cash (0% Return)",
                line=dict(color=SLATE, width=2, dash="dash"),
                hovertemplate="Year %{x}<br><b>Idle Cash:</b> PKR %{y:,.0f}<extra></extra>",
            )
        )
        apply_clean_layout(fig_growth, height=370, title=f"{horizon_years}-Year Compounding Projection ({profile_name})")
        fig_growth.update_layout(
            hovermode="x unified",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        )
        fig_growth.update_xaxes(title="Year", dtick=1, gridcolor="#17362D")
        fig_growth.update_yaxes(title="Portfolio Value (PKR)", tickformat=",", gridcolor=GRID_COLOR)
        st.plotly_chart(fig_growth, theme=None, width="stretch", config={"displayModeBar": False})

    b_left, b_right = st.columns([1.15, 1.0])

    with b_left:
        with st.container(border=True):
            split_df = pd.DataFrame({
                "Component": ["Cumulative Fees", "Halal Profit Earned", "Cash Contributed"],
                "PKR": [total_fees, total_profit, total_contributed],
                "Color": [SLATE, TEAL, NAVY_MID],
            })
            fig_split = go.Figure(
                go.Bar(
                    y=split_df["Component"],
                    x=split_df["PKR"],
                    orientation="h",
                    marker_color=split_df["Color"],
                    text=[f"PKR {v:,.0f}" for v in split_df["PKR"]],
                    textposition="outside",
                    hovertemplate="<b>%{y}</b>: PKR %{x:,.0f}<extra></extra>",
                )
            )
            apply_clean_layout(fig_split, height=255, title=f"Year-{horizon_years} Contributions, Profit and Fees")
            max_x = max(split_df["PKR"]) * 1.28 if len(split_df) else 100
            fig_split.update_xaxes(range=[0, max_x], tickformat=",", gridcolor=GRID_COLOR, title="PKR")
            fig_split.update_yaxes(title="")
            st.plotly_chart(fig_split, theme=None, width="stretch", config={"displayModeBar": False})

    with b_right:
        with st.container(border=True):
            st.markdown(f"#### Shariah Purification & Zakat (Year {horizon_years})")
            shariah = calculate_shariah_obligations(final_value, weights, nisab_pkr)
            s1, s2 = st.columns(2)
            s1.metric("Charity Purification (1.5%)", f"PKR {shariah['purification_charity']:,.0f}")
            s2.metric(
                f"Zakat 2.5% ({'Above' if shariah['above_nisab'] else 'Below'} Nisab)",
                f"PKR {shariah['zakat_payable']:,.0f}",
                help="Nisab is compared with zakatable assets.",
            )
            st.caption(
                f"Est. annual equity dividends: **PKR {shariah['annual_dividends']:,.0f}** • "
                f"Zakatable asset base: **PKR {shariah['zakatable_assets']:,.0f}** "
                "(100% of Money Market & Sukuk + 40% current-asset proxy on KMI-30 ETFs)."
            )

    with st.expander("View Year-by-Year Projection Schedule"):
        st.dataframe(
            proj_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Total Contributed": st.column_config.NumberColumn(format="PKR %,d"),
                "BachatWise Net Value": st.column_config.NumberColumn(format="PKR %,d"),
                "Idle Cash (0% Return)": st.column_config.NumberColumn(format="PKR %,d"),
                "Inflation-Adjusted Value": st.column_config.NumberColumn(format="PKR %,d"),
                "Cumulative Fees": st.column_config.NumberColumn(format="PKR %,d"),
            },
        )

# ===========================================================================
# TAB 3: One-Click Rebalancing & Dynamic Sample Cohort
# ===========================================================================
with tab3:
    st.markdown("#### Automated ±5% Drift-Rebalancing Engine")
    with st.container(border=True):
        sc_col, bal_col = st.columns([1.45, 1.0])
        with sc_col:
            scenario = st.segmented_control(
                "Pick a market shock scenario:",
                options=list(SCENARIO_PRESETS.keys()) + ["Custom Sliders"],
                default="KMI-30 Rally (+30%)",
            )
            if not scenario:
                scenario = "KMI-30 Rally (+30%)"
        with bal_col:
            demo_balance = st.number_input("Portfolio Balance to Test (PKR)", 5000, 10_000_000, 200000, 10000)

        if scenario == "Custom Sliders":
            sh1, sh2, sh3 = st.columns(3)
            mm_shock = sh1.slider("Money Market Move (%)", -5, 20, 6)
            sukuk_shock = sh2.slider("Ijarah Sukuk Move (%)", -10, 25, 8)
            eq_shock = sh3.slider("KMI-30 Equity Move (%)", -35, 50, 30)
        else:
            mm_shock, sukuk_shock, eq_shock = SCENARIO_PRESETS[scenario]

    drift_df, triggered, updated_val, max_drift_pts = simulate_drift_rebalancing(
        demo_balance, weights, mm_shock, sukuk_shock, eq_shock
    )

    if triggered:
        st.warning(
            f"**Auto-Rebalance Triggered** (Max Drift: **{max_drift_pts:.1f}% pts**, exceeds ±5.0% limit). "
            f"Updated value: **PKR {updated_val:,.0f}** — execute the automated Buy/Sell orders below."
        )
    else:
        st.success(
            f"**No Rebalance Needed** (Max Drift: **{max_drift_pts:.1f}% pts**, inside ±5.0% tolerance band). "
            f"Updated value: **PKR {updated_val:,.0f}**."
        )

    rc_left, rc_right = st.columns(2)

    with rc_left:
        with st.container(border=True):
            fig_weights = go.Figure()
            fig_weights.add_trace(
                go.Bar(name="Target (%)", x=drift_df["Asset Class"], y=drift_df["Target Weight (%)"], marker_color=SLATE)
            )
            fig_weights.add_trace(
                go.Bar(
                    name="Post-Shock (%)",
                    x=drift_df["Asset Class"],
                    y=drift_df["Drifted Weight (%)"],
                    marker_color=AMBER if triggered else TEAL,
                )
            )
            apply_clean_layout(fig_weights, height=295, title="Target vs. Drifted Portfolio Weights")
            fig_weights.update_layout(barmode="group", legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
            fig_weights.update_yaxes(title="Weight (%)", gridcolor=GRID_COLOR)
            st.plotly_chart(fig_weights, theme=None, width="stretch", config={"displayModeBar": False})

    with rc_right:
        with st.container(border=True):
            bar_colors = [AMBER if abs(d) > 5.0 else TEAL for d in drift_df["Drift (% pts)"]]
            fig_drift = go.Figure(
                go.Bar(
                    x=drift_df["Asset Class"],
                    y=drift_df["Drift (% pts)"],
                    marker_color=bar_colors,
                    text=[f"{d:+.1f} pts" for d in drift_df["Drift (% pts)"]],
                    textposition="outside",
                )
            )
            fig_drift.add_hline(y=5.0, line_dash="dash", line_color=CRIMSON, annotation_text="+5% limit", annotation_position="top right")
            fig_drift.add_hline(y=-5.0, line_dash="dash", line_color=CRIMSON, annotation_text="-5% limit", annotation_position="bottom right")
            lim = max(9.0, max(abs(d) for d in drift_df["Drift (% pts)"]) + 3.0)
            apply_clean_layout(fig_drift, height=295, title="Drift Deviation vs. ±5% Threshold")
            fig_drift.update_yaxes(title="Drift (% points)", range=[-lim, lim], gridcolor=GRID_COLOR, zeroline=True, zerolinecolor=TEXT_MUTED)
            st.plotly_chart(fig_drift, theme=None, width="stretch", config={"displayModeBar": False})

    with st.container(border=True):
        st.markdown("**Automated Rebalancing Trade Sheet**")
        st.dataframe(
            drift_df[["Asset Class", "Target Weight (%)", "Drifted Weight (%)", "Drift (% pts)", "Current Value (PKR)", "Trade Amount (PKR)", "Action"]],
            width="stretch",
            hide_index=True,
            column_config={
                "Target Weight (%)": st.column_config.NumberColumn(format="%.1f%%"),
                "Drifted Weight (%)": st.column_config.NumberColumn(format="%.1f%%"),
                "Drift (% pts)": st.column_config.NumberColumn(format="%+.1f pts"),
                "Current Value (PKR)": st.column_config.NumberColumn(format="PKR %,d"),
                "Trade Amount (PKR)": st.column_config.NumberColumn(format="PKR %+,d"),
            },
        )

    st.divider()
    st.markdown("#### Simulated Pakistani Investor Cohort (12 Users — Formula Verified)")

    df_users = get_synthetic_investor_cohort()
    f1, f2 = st.columns(2)
    seg_filter = f1.multiselect("Filter by Segment", sorted(df_users["Segment"].unique()), default=sorted(df_users["Segment"].unique()))
    city_filter = f2.multiselect("Filter by City", sorted(df_users["City"].unique()), default=sorted(df_users["City"].unique()))

    filtered_users = df_users[
        df_users["Segment"].isin(seg_filter if seg_filter else df_users["Segment"].unique())
        & df_users["City"].isin(city_filter if city_filter else df_users["City"].unique())
    ]

    u1, u2, u3, u4 = st.columns(4)
    u1.metric("Users Shown", f"{len(filtered_users)}", border=True)
    u2.metric("Combined AUM", f"PKR {filtered_users['Current Balance (PKR)'].sum():,.0f}", border=True)
    u3.metric("Average Risk Score", f"{filtered_users['Risk Score'].mean():.1f} / 100" if len(filtered_users) else "—", border=True)
    plus_rate = filtered_users["Plus Member"].eq("Yes").mean() * 100 if len(filtered_users) else 0.0
    u4.metric("Plus Adoption", f"{plus_rate:.0f}%", border=True)

    if len(filtered_users) > 0:
        cu1, cu2 = st.columns(2)
        with cu1:
            with st.container(border=True):
                seg_aum = filtered_users.groupby("Segment", as_index=False)["Current Balance (PKR)"].sum()
                fig_seg = px.bar(
                    seg_aum,
                    x="Segment",
                    y="Current Balance (PKR)",
                    color="Segment",
                    color_discrete_sequence=[NAVY_MID, BLUE, TEAL],
                )
                apply_clean_layout(fig_seg, height=270, title="Total AUM by Customer Segment")
                fig_seg.update_layout(showlegend=False)
                fig_seg.update_yaxes(tickformat=",", gridcolor=GRID_COLOR, title="AUM (PKR)")
                fig_seg.update_xaxes(title="")
                st.plotly_chart(fig_seg, theme=None, width="stretch", config={"displayModeBar": False})

        with cu2:
            with st.container(border=True):
                tier_cnt = filtered_users["Portfolio Tier"].value_counts().reset_index()
                tier_cnt.columns = ["Portfolio Tier", "Users"]
                fig_tier = px.pie(
                    tier_cnt,
                    names="Portfolio Tier",
                    values="Users",
                    hole=0.55,
                    color_discrete_sequence=[NAVY_MID, BLUE, TEAL, AMBER, SLATE],
                )
                apply_clean_layout(fig_tier, height=270, title="Investor Distribution by Portfolio Tier")
                fig_tier.update_layout(legend=dict(orientation="h", yanchor="bottom", y=-0.22, xanchor="center", x=0.5))
                st.plotly_chart(fig_tier, theme=None, width="stretch", config={"displayModeBar": False})

    st.dataframe(
        filtered_users,
        width="stretch",
        hide_index=True,
        column_config={
            "Risk Score": st.column_config.ProgressColumn("Risk Score", min_value=0, max_value=100, format="%d / 100"),
            "Initial (PKR)": st.column_config.NumberColumn(format="PKR %,d"),
            "Monthly (PKR)": st.column_config.NumberColumn(format="PKR %,d"),
            "Current Balance (PKR)": st.column_config.NumberColumn(format="PKR %,d"),
        },
    )
    st.download_button(
        "Download sample_investors.csv",
        data=df_users.to_csv(index=False).encode("utf-8"),
        file_name="sample_investors.csv",
        mime="text/csv",
    )

# ===========================================================================
# TAB 4: Clean Business Model & Break-Even Simulator
# ===========================================================================
with tab4:
    st.caption(
        "Default inputs match the Assignment 3 Year-1 worked example (10,000 investors, PKR 75,000 avg. AUM, "
        "0.75% advisory fee, 20% Plus adoption at PKR 3,000/yr, 0.25% AMC trail on 60% of AUM)."
    )

    with st.container(border=True):
        top1, top2, top3 = st.columns(3)
        active_users = top1.slider("Active Investors", 1000, 50000, 10000, 1000)
        avg_aum = top2.slider("Avg. Balance per User (PKR)", 10000, 300000, 75000, 5000)
        plus_adoption_pct = top3.slider("BachatWise Plus Adoption (%)", 0, 50, 20, 1)

        with st.expander("More Pricing & Cost Assumptions"):
            ex1, ex2, ex3 = st.columns(3)
            advisory_fee_pct = ex1.slider("Annual Advisory Fee (%)", 0.25, 1.50, 0.75, 0.05)
            plus_annual_price = ex1.number_input("Plus Price (PKR/Year)", 1200, 12000, 3000, 300)
            partner_amc_share_pct = ex2.slider("AUM in Partner AMCs (%)", 0, 100, 60, 5)
            amc_trail_pct = ex2.slider("Partner AMC Trail (%)", 0.0, 0.50, 0.25, 0.05)
            cac_per_user = ex3.number_input("Acquisition Cost / User (PKR)", 50, 1000, 200, 50)
            api_cost_per_user = ex3.number_input("Cloud, e-KYC & Raast API / User (PKR)", 50, 600, 240, 20)

    fixed_tech_cost = 4_800_000.0
    compliance_audit_cost = 1_800_000.0

    econ = compute_platform_economics(
        active_users, avg_aum, advisory_fee_pct, plus_adoption_pct, plus_annual_price,
        partner_amc_share_pct, amc_trail_pct, fixed_tech_cost, api_cost_per_user,
        cac_per_user, compliance_audit_cost,
    )

    e1, e2, e3, e4, e5 = st.columns(5)
    e1.metric("Total Platform AUM", f"PKR {econ['total_aum']/1e6:,.1f}M", border=True)
    e2.metric("Annual Revenue", f"PKR {econ['total_revenue']/1e6:,.2f}M", delta=f"PKR {econ['rev_per_user']:,.0f}/user", border=True)
    e3.metric("Operating Costs", f"PKR {econ['total_costs']/1e6:,.2f}M", delta=f"PKR {econ['cost_per_user']:,.0f}/user", delta_color="inverse", border=True)
    e4.metric("Net EBITDA", f"PKR {econ['ebitda']/1e6:,.2f}M", delta=f"{econ['margin_pct']:.1f}% margin", border=True)
    e5.metric("Break-Even Scale", f"{econ['breakeven_users']:,} users" if econ["breakeven_users"] else "Unreachable", border=True)

    b1, b2 = st.columns(2)

    with b1:
        with st.container(border=True):
            cats = ["Advisory Fee", "Plus Sub.", "AMC Trail", "Total Rev", "Total Costs", "Net EBITDA"]
            vals_m = [
                econ["advisory_rev"] / 1e6,
                econ["plus_rev"] / 1e6,
                econ["trail_rev"] / 1e6,
                econ["total_revenue"] / 1e6,
                econ["total_costs"] / 1e6,
                econ["ebitda"] / 1e6,
            ]
            colors = [BLUE, BLUE, BLUE, NAVY_MID, SLATE, TEAL if econ["ebitda"] >= 0 else CRIMSON]
            fig_pnl = go.Figure(
                go.Bar(
                    x=cats,
                    y=vals_m,
                    marker_color=colors,
                    text=[f"{v:.2f}M" for v in vals_m],
                    textposition="outside",
                )
            )
            apply_clean_layout(fig_pnl, height=345, title="Revenue Streams vs. Costs & EBITDA (PKR M)")
            fig_pnl.update_yaxes(title="PKR (Millions)", gridcolor=GRID_COLOR, zeroline=True, zerolinecolor=TEXT_MUTED)
            st.plotly_chart(fig_pnl, theme=None, width="stretch", config={"displayModeBar": False})

    with b2:
        with st.container(border=True):
            be_u = econ["breakeven_users"]
            max_users = max(20000, int(active_users * 1.4), int(be_u * 1.35) if (be_u and be_u <= 100000) else 25000)
            scale_users = np.linspace(1000, max_users, 30)
            scale_rev = (scale_users * econ["rev_per_user"]) / 1e6
            scale_cost = (fixed_tech_cost + compliance_audit_cost + scale_users * (api_cost_per_user + cac_per_user)) / 1e6

            fig_be = go.Figure()
            fig_be.add_trace(go.Scatter(x=scale_users, y=scale_rev, mode="lines", name="Revenue", line=dict(color=TEAL, width=3)))
            fig_be.add_trace(go.Scatter(x=scale_users, y=scale_cost, mode="lines", name="Total Costs", line=dict(color=CRIMSON, width=2.4, dash="dash")))
            fig_be.add_trace(
                go.Scatter(
                    x=[active_users],
                    y=[econ["total_revenue"] / 1e6],
                    mode="markers",
                    name="Current Scale",
                    marker=dict(size=11, color=NAVY_MID, line=dict(color="#FFFFFF", width=2)),
                    hovertemplate=f"<b>Current: {active_users:,} users</b><br>Revenue: PKR %{{y:.2f}}M<extra></extra>",
                )
            )
            if be_u and be_u <= max_users:
                fig_be.add_trace(
                    go.Scatter(
                        x=[be_u],
                        y=[(be_u * econ["rev_per_user"]) / 1e6],
                        mode="markers+text",
                        name="Break-Even",
                        marker=dict(size=12, color=AMBER, symbol="diamond"),
                        text=[f"Break-Even: {be_u:,}"],
                        textposition="top left",
                        textfont=dict(size=11, color=AMBER),
                    )
                )
            apply_clean_layout(fig_be, height=345, title="Operating Leverage & Break-Even Curve")
            fig_be.update_layout(hovermode="x unified", legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0))
            fig_be.update_xaxes(title="Active Investors", tickformat=",", gridcolor="#17362D")
            fig_be.update_yaxes(title="PKR (Millions)", gridcolor=GRID_COLOR)
            st.plotly_chart(fig_be, theme=None, width="stretch", config={"displayModeBar": False})

    with st.expander("View Detailed Annual P&L Statement"):
        pnl_df = pd.DataFrame([
            {"Line Item": "Advisory Fee Revenue (AUM)", "Per User / Yr": econ["advisory_rev"] / active_users, "Annual Total": econ["advisory_rev"]},
            {"Line Item": f"BachatWise Plus ({econ['plus_subscribers']:,} users)", "Per User / Yr": econ["plus_rev"] / active_users, "Annual Total": econ["plus_rev"]},
            {"Line Item": "Partner AMC Trail Rebate", "Per User / Yr": econ["trail_rev"] / active_users, "Annual Total": econ["trail_rev"]},
            {"Line Item": "TOTAL ANNUAL REVENUE", "Per User / Yr": econ["rev_per_user"], "Annual Total": econ["total_revenue"]},
            {"Line Item": "Engineering, Product & Support (Fixed)", "Per User / Yr": -fixed_tech_cost / active_users, "Annual Total": -fixed_tech_cost},
            {"Line Item": "Cloud, NADRA e-KYC & Raast APIs", "Per User / Yr": -econ["api_kyc_cost"] / active_users, "Annual Total": -econ["api_kyc_cost"]},
            {"Line Item": "Marketing & Acquisition (CAC)", "Per User / Yr": -econ["marketing_cost"] / active_users, "Annual Total": -econ["marketing_cost"]},
            {"Line Item": "SECP, CDC & Shariah Audit (Fixed)", "Per User / Yr": -compliance_audit_cost / active_users, "Annual Total": -compliance_audit_cost},
            {"Line Item": "TOTAL OPERATING COSTS", "Per User / Yr": -econ["cost_per_user"], "Annual Total": -econ["total_costs"]},
            {"Line Item": "NET OPERATING PROFIT (EBITDA)", "Per User / Yr": econ["profit_per_user"], "Annual Total": econ["ebitda"]},
        ])
        st.dataframe(
            pnl_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Per User / Yr": st.column_config.NumberColumn(format="PKR %,.2f"),
                "Annual Total": st.column_config.NumberColumn(format="PKR %,.0f"),
            },
        )
