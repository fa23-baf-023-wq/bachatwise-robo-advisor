# BachatWise — Shariah-Compliant Robo-Advisory Prototype

**Course:** Financial Innovation and Technology (Assignment 4)  
**Primary Fintech Model:** Robo-Advisory and Wealth Tech  
**Tagline:** *Automated, Halal Wealth Building — Built for Pakistan's Next Generation.*

## Overview
BachatWise is an interactive Streamlit prototype demonstrating the core financial logic and business model designed in Assignment 3. It helps Pakistani university students, digital freelancers, and early-career professionals invest in Shariah-compliant portfolios starting from PKR 1,000.

## Key Features Implemented
1. **Algorithmic Risk Profiler & Halal Portfolio Builder:** Calculates a 1–100 risk score and assigns users to one of five Shariah-screened model portfolios (Conservative to Aggressive Growth) across Islamic Money Market Funds, Government Ijarah Sukuk, and KMI-30 Shariah Equity ETFs.
2. **Freelance Auto-Save & Wealth Growth Projection:** Compares net compounded growth (after 0.75% annual AUM advisory fee and 0% front-end load) against idle bank cash and inflation-adjusted purchasing power.
3. **Shariah Dividend Purification & Zakat Estimator:** Estimates annual equity dividend charity purification (1.5% illustrative ratio) and Nisab-adjusted Zakat (2.5%).
4. **Automated ±5% Drift Rebalancing & Sample Cohort Explorer:** Simulates market price shocks to trigger Buy/Sell rebalancing trades and loads synthetic investor profiles from `sample_investors.csv`.
5. **Platform Revenue Model Simulator:** Models BachatWise's hybrid revenue streams (0.75% AUM advisory fee, PKR 3,000/yr BachatWise Plus subscription, and 0.25% partner AMC trail) against operating costs and EBITDA.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Disclaimer
This application is an **educational prototype** built for university coursework and uses simulated assumptions and synthetic data. It does not constitute financial, tax, or Shariah legal advice.
