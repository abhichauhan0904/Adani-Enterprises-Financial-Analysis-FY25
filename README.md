# Adani Enterprises Financial Analysis — FY2024-25

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Presentation](https://img.shields.io/badge/Presentation-PowerPoint-orange.svg)](Presentation/Adani_Enterprises_FY25_Financial_Analysis.pptx)
[![Financial Year](https://img.shields.io/badge/Fiscal%20Year-FY25-blue.svg)](#)
[![Consolidated](https://img.shields.io/badge/Statements-Consolidated-green.svg)](#)

A comprehensive financial and ratio analysis of **Adani Enterprises Limited (AEL)** for FY2024-25, covering profitability, solvency, liquidity, efficiency, debt coverage, and investment returns.

> **Note:** Reported FY25 net profit includes a ₹3,946 crore exceptional gain from the Adani Wilmar OFS. This repository distinguishes headline results from the source presentation's adjusted-performance context where relevant.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Business Problem](#business-problem)
- [Key Findings](#key-findings)
- [Visual Analysis](#visual-analysis)
- [Business Recommendations](#business-recommendations)
- [Methodology](#methodology)
- [Repository Navigation](#repository-navigation)
- [Deliverables](#deliverables)
- [Author](#author)
- [References](#references)

## Project Overview

This portfolio project evaluates AEL's consolidated financial performance and balance-sheet position at 31 March 2025. It integrates the company's income statement, asset-liability structure, and key financial ratios into a decision-oriented analysis.

**Project objectives**

1. Assess year-on-year financial performance.
2. Evaluate short-term and long-term financial risk.
3. Measure operating efficiency and asset utilization.
4. Analyze profitability and shareholder returns.
5. Translate ratio outcomes into business recommendations.

## Business Problem

Adani Enterprises is deploying substantial capital into airports, new energy, roads, mining, and related infrastructure. The central analytical question is whether earnings growth and debt coverage can support the higher balance-sheet scale and rising leverage.

The analysis addresses:

- Is short-term liquidity adequate?
- Is the debt structure sustainable?
- Are fixed obligations well covered?
- Are assets and working capital being used efficiently?
- Are profitability and return metrics improving for shareholders?

## Key Findings

| Area | FY24 | FY25 | Decision Insight |
|---|---:|---:|---|
| Revenue from operations | ₹96,421 Cr | ₹97,895 Cr | Modest 1.5% growth |
| Total income | ₹98,282 Cr | ₹1,00,365 Cr | Top-line growth remained limited |
| Net profit | ₹3,335 Cr | ₹8,005 Cr | Exceptional gain materially elevated reported PAT |
| EBITDA | ₹12,522 Cr | ₹20,668 Cr | 65% increase in the source presentation |
| Total assets | ₹1,60,732 Cr | ₹1,98,136 Cr | 23% balance-sheet expansion |
| Total equity | ₹44,186 Cr | ₹56,470 Cr | QIP and retained earnings supported net worth |
| Long-term borrowings | ₹43,718 Cr | ₹64,601 Cr | 48% increase |
| Operating margin | 10.47% | 13.06% | 260 bps improvement |
| Net profit margin | 3.39% | 7.98% | Exceptional gain included |
| ROCE | 8.10% | 12.44% | Above source presentation's indicative debt cost |

### Strong points

- DSCR improved to **2.61x** from **2.54x**.
- ISCR remained strong at **3.41x**.
- Operating margin improved to **13.06%**.
- Debtors turnover improved to **11.15x**, with collection period falling from 37 to 32 days.
- EPS increased from ₹27.24 to ₹60.55.

### Areas requiring monitoring

- Current ratio remained at **0.86**, below the conventional 2.0 benchmark.
- Quick ratio remained at **0.64**, below the conventional 1.0 benchmark.
- Debt-equity increased from **1.13x** to **1.35x**.
- Asset turnover fell from **0.64x** to **0.51x**.
- Inventory turnover fell from **7.64x** to **6.34x**.
- Finance cost ratio increased from 4.7% to 6.1%.

## Visual Analysis

### Income statement performance

![Income Statement Comparison](Visualizations/income_statement_comparison.png)

### Balance sheet scale

![Balance Sheet Comparison](Visualizations/balance_sheet_comparison.png)

### Liquidity position

![Liquidity Ratios](Visualizations/liquidity_ratios.png)

### Debt service coverage

![Coverage Ratios](Visualizations/coverage_ratios.png)

### Profitability and shareholder returns

![Profitability and Returns](Visualizations/profitability_returns.png)

## Business Recommendations

1. **Accelerate capex monetization:** Convert airports, solar, roads, and mining investments into recurring revenue and operating cash flow.
2. **Manage leverage actively:** Match borrowings to project cash-flow timing and stagger debt maturities.
3. **Protect debt coverage:** Maintain DSCR and ISCR buffers as interest and principal obligations rise.
4. **Improve working-capital efficiency:** Reduce inventory days and preserve the favorable 45-day supplier-credit float.
5. **Monitor normalized earnings:** Report adjusted performance separately because the AWL OFS gain is not recurring.
6. **Strengthen project-level governance:** Evaluate new investments against ROCE, cash conversion, and payback criteria.

## Methodology

The source presentation was used to extract consolidated FY24 and FY25 values. Financial ratios and category findings were classified by liquidity, solvency, coverage, activity, profitability, and return. Supporting charts were generated only from reported or explicitly derived values.

Detailed methodology is available in [Documentation/METHODLOGY.md](Documentation/METHODLOGY.md).

## Repository Navigation

| Folder | Purpose |
|---|---|
| [Executive_Summary/](Executive_Summary/) | Concise management summary |
| [Presentation/](Presentation/) | Original PowerPoint deliverable |
| [Reports/](Reports/) | Written financial analysis |
| [Data/](Data/) | Source-derived CSV datasets |
| [Analysis/](Analysis/) | Reproducible visualization script |
| [Visualizations/](Visualizations/) | Professional PNG charts |
| [Documentation/](Documentation/) | Methodology and project notes |
| [References/](References/) | Sources and references |

## Deliverables

- [PowerPoint presentation](Presentation/Adani_Enterprises_FY25_Financial_Analysis.pptx)
- [PDF report](Reports/Adani_Enterprises_FY25_Financial_Analysis.pdf)
- [Executive summary](Executive_Summary/Executive_Summary.md)
- [Full financial analysis report](Reports/Financial_Analysis_Report.md)
- [Key financial metrics](Data/key_financial_metrics.csv)
- [Ratio metrics](Data/ratio_metrics.csv)

## Reproduce Visualizations

```bash
python -m pip install -r requirements.txt
python Analysis/generate_visualizations.py
```

## Author

**Abhishek Chauhan**  
GitHub: [@abhichauhan0904](https://github.com/abhichauhan0904)

## References

- Adani Enterprises FY2024-25 financial information summarized in the project presentation.
- BSE filing dated 1 May 2025, cited in the presentation.
- See [References/SOURCES.md](References/SOURCES.md).

## Disclaimer

This repository is for educational and portfolio-analysis purposes. It is not investment advice and is not an independent audit of the issuer's financial statements.
