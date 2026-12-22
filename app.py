"""Run:  python vip_fix.py your_app.py   ->  creates bachatwise_vip.py"""
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("Usage: python vip_fix.py your_app.py")
src = Path(sys.argv[1])
code = src.read_text(encoding="utf-8-sig")
missed = []


def patch(old, new, count=1):
    global code
    if code.count(old) != count:
        missed.append(old.strip())
    else:
        code = code.replace(old, new)


CSS = '''st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Marcellus&display=swap');
.block-container h3, .block-container h4, .bw-banner-title {font-family:'Marcellus',Georgia,serif !important;}
.bw-banner {background:repeating-linear-gradient(45deg,transparent 0 22px,rgba(201,162,75,.08) 22px 23px),repeating-linear-gradient(-45deg,transparent 0 22px,rgba(201,162,75,.08) 22px 23px),linear-gradient(115deg,#06241C,#0B3B2E 60%,#14513F);border:1px solid #C9A24B;border-bottom:5px solid #C9A24B;border-radius:18px;padding:2rem 2.2rem;box-shadow:0 16px 36px rgba(6,36,28,.25);}
.bw-banner-title {font-size:2.1rem;color:#F3E3B3;}
.bw-banner-sub {color:#EAF1EC;}
.bw-pill {background:#06241C;border-color:#C9A24B;color:#F3E3B3;}
.bw-caption-card {background:#FFFFFF;border-color:#E4D7AE;border-left:5px solid #C9A24B;}
[data-testid="stMetric"] {background:#FFFFFF;border-top:3px solid #C9A24B !important;box-shadow:0 6px 18px rgba(11,59,46,.08);}
[data-testid="stMetricValue"] {color:#0B3B2E;font-size:1.45rem;}
[role="tab"] {padding:.5rem 1.2rem;font-weight:600;}
[role="tab"][aria-selected="true"] {background:#0B3B2E;border-radius:10px 10px 0 0;}
[role="tab"][aria-selected="true"] p {color:#F3E3B3;}
</style>""", unsafe_allow_html=True)

'''

# Premium look
patch("# Color Palette\n", CSS + "# Color Palette\n")
for old, new in [
    ('NAVY = "#0F2544"', 'NAVY = "#06241C"'),
    ('NAVY_MID = "#1B365D"', 'NAVY_MID = "#0B3B2E"'),
    ('TEAL = "#0F766E"', 'TEAL = "#1F7A5C"'),
    ('BLUE = "#3B82F6"', 'BLUE = "#C9A24B"'),
    ('"#93C5FD"', '"#EBD9A8"'),
    ('"#5EEAD4"', '"#9CCBB5"'),
]:
    patch(old, new)

# 1. Rally scenario now triggers rebalancing
patch('"KMI-30 Rally (+30%)": (6, 8, 30),', '"KMI-30 Rally (+30%)": (1, 2, 30),')

# 2. No Buy/Sell orders inside the tolerance band
patch(
    "return pd.DataFrame(records), (max_abs_drift > DRIFT_THRESHOLD), new_total, max_abs_drift * 100",
    """df = pd.DataFrame(records)
    triggered = max_abs_drift > DRIFT_THRESHOLD
    if not triggered:
        df["Trade Amount (PKR)"] = 0
        df["Action"] = "Hold"
    return df, triggered, new_total, max_abs_drift * 100""",
)

# 3. Zakat: Ramadan 2026 nisab, compared with zakatable assets
patch("if portfolio_value >= nisab_pkr else 0.0", "if zakatable_assets >= nisab_pkr else 0.0")
patch('"above_nisab": portfolio_value >= nisab_pkr,', '"above_nisab": zakatable_assets >= nisab_pkr,')
patch("1_000_000, 180000, 10000)", "1_000_000, 503529, 10000)")

# 4. Projection return matches the annual rate
patch("monthly_gross = gross_annual_return / 12.0",
      "monthly_gross = (1.0 + gross_annual_return) ** (1 / 12) - 1")

# 5. Horizon under 2 years is always Conservative
patch("def select_portfolio(risk_score: int) -> tuple:\n",
      "def select_portfolio(risk_score: int, horizon_years: int = 99) -> tuple:\n"
      "    if horizon_years < 2:\n"
      '        return "Conservative", MODEL_PORTFOLIOS["Conservative"]\n')
patch("select_portfolio(risk_score)", "select_portfolio(risk_score, horizon_years)", 2)
patch("select_portfolio(score)", "select_portfolio(score, horizon)")
patch("Cautious (Mod. Conservative)", "Cautious (Conservative)")
patch("(Moderately Conservative tier).",
      "(Moderately Conservative tier). A horizon under 2 years is always Conservative.")

# 6. Typed values survive income-type changes
patch("    if _k not in st.session_state:\n        st.session_state[_k] = _v\n",
      "    st.session_state[_k] = st.session_state.get(_k, _v)\n")

# 7. Smaller fixes: Nisab arrow, HTML escaping, chart title
patch('"Annual Zakat (2.5%)",',
      "f\"Zakat 2.5% ({'Above' if shariah['above_nisab'] else 'Below'} Nisab)\",")
patch('delta="Above Nisab" if shariah["above_nisab"] else "Below Nisab",',
      'help="Nisab is compared with zakatable assets.",')
patch("import math\n", "import html\nimport math\n")
patch('display_name = investor_name.strip() or "Investor"',
      'display_name = html.escape(investor_name.strip() or "Investor")')
patch('title=f"Where Your Year-{horizon_years} Wealth Comes From"',
      'title=f"Year-{horizon_years} Contributions, Profit and Fees"')

if missed:
    sys.exit("Nothing written. These lines did not match:\n" + "\n".join(missed))

compile(code, "bachatwise_vip.py", "exec")
out = src.with_name("bachatwise_vip.py")
out.write_text(code, encoding="utf-8")

THEME = """[theme]
base = "light"
primaryColor = "#9C7A2B"
backgroundColor = "#F4F7F5"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#14231F"

[theme.sidebar]
backgroundColor = "#06241C"
secondaryBackgroundColor = "#0F3A2D"
textColor = "#F1EBD8"
primaryColor = "#D4AF5A"
"""
cfg = src.parent / ".streamlit" / "config.toml"
cfg.parent.mkdir(exist_ok=True)
backup = cfg.with_name("config.toml.bak")
if cfg.exists() and not backup.exists():
    backup.write_bytes(cfg.read_bytes())
cfg.write_text(THEME, encoding="utf-8")
print("Done. Now run: streamlit run", out.name)
