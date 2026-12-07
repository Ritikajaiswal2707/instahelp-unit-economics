# Can InstaHelp get Urban Company to breakeven by Q3 FY28?

This is an independent "what has to be true" test of Urban Company's target. It uses the company's reported filings, an Excel model and a small queueing simulation. I am not affiliated with Urban Company.

**Deck (PDF):** [Can InstaHelp Get Urban Company to Breakeven by Q3 FY28?](https://drive.google.com/file/d/1V4-jkOTnXbycY6AVRnHgr3G3TmbWXxCc/view?usp=sharing)

## The question
Urban Company targets consolidated Adjusted EBITDA breakeven by Q3 FY28 (the December 2027 quarter). In Q2 FY27:
- InstaHelp, its 10-minute house-help service, lost **₹174 Cr**.
- The rest of the business made **₹30 Cr**.

What has to be true for these two to offset by Q3 FY28?

## The answer (base case)
On its current trajectory, Urban Company is unlikely to reach consolidated breakeven by Q3 FY28.

- **The gap:** InstaHelp's loss per order has to fall from ₹279 to about ₹44. That means roughly 31% a quarter for five quarters, against 19–23% in the last two.
- **What it would take:** either order value rises sharply toward management's ₹300 target without slowing demand, or InstaHelp's growth is deliberately slowed.

| Q3 FY28, base case | ₹ Cr |
|---|---|
| Core India ex-InstaHelp | +86 |
| International | +7 |
| Native | −9 |
| InstaHelp | −235 |
| **Consolidated Adj. EBITDA** | **−151** |

**Base-case levers (my assumptions):**
- Core profit +40% YoY
- International +30% YoY
- Native flat at −₹9 Cr a quarter
- InstaHelp orders +25% QoQ
- InstaHelp loss per order −15% QoQ

The model's grid shows which combinations of InstaHelp order growth and loss-per-order cuts do break even.

## What is in this repo
| Path | What it is |
|---|---|
| `data/instahelp_reported.csv` | Six quarters of reported figures, Q1 FY26 to Q2 FY27 |
| `model/InstaHelp_Breakeven_Model.xlsx` | The model, with six tabs (listed below) |
| `model/build_model.py` | Rebuilds the workbook from the data |
| `sim/simulate.py` | Micro-market simulation: helpers needed for a 10- vs 25-minute promise, and the utilization left |
| `sim/results.csv`, `sim/utilization_chart.png` | Simulation output |
| `sim/README.md` | How the simulation works and its limits |
| `analysis/experience_curve.py` | Cost-curve fit, the NOV needed for breakeven, chart and results |

The workbook's six tabs:
- **Data:** the reported figures, with arithmetic checks.
- **Mgmt_Targets:** what management said on the earnings call.
- **Bridge:** projections to Q3 and Q4 FY28, with the FY31 glidepath check and the breakeven grid.
- **Sensitivity:** per-order P&L.
- **Sim_Results:** the simulation output.
- **Cost_Curve:** the order value needed for breakeven, from the cost-curve fit.

## Key findings from the filings
- **Loss per order is falling, but total burn is rising.** Loss per order fell from ₹447 to ₹346 to ₹279 over three quarters, while the total loss grew from ₹119 Cr to ₹132 Cr to ₹174 Cr as orders grew 2.3x.
- **Order value is falling.** Net order value fell from ₹172 in Q3 FY26 to ₹114 in Q2 FY27, on "competitive intensity and introductory pricing for new users". Management's target is about ₹300.
- **The fully loaded cost per order (NOV + loss) is about ₹393** in Q2 FY27, against ₹114 paid by the customer.
- **The core business is seasonal:** Q1 and Q3 are strong, Q2 and Q4 are weak. Projections therefore use year-on-year growth on the same quarter. Q3 FY28 is a seasonal peak, and Q4 FY28 is harder.
- **Management puts InstaHelp's standalone breakeven "as far out as FY31".** The Q3 FY28 target relies on the rest of the business absorbing InstaHelp's loss.

## Cost curve (deeper analysis)
`analysis/experience_curve.py` fits InstaHelp's fully loaded cost per order (NOV + loss per order) against cumulative orders on a log-log scale.

- **Cost falls about 12–15% per doubling of cumulative orders.** R² is 0.68 on the four post-launch quarters and 0.96 on all six.
- **All the improvement came from cost.** Since Q4 FY26, cost per order fell ₹204; lower prices gave back ₹36 of it.
- **At today's ₹114 NOV, InstaHelp still loses ₹218–517 Cr in Q3 FY28.** That is worse than Q2 FY27, because scale keeps adding loss-making orders.
- **Price, not scale, decides breakeven.** Consolidated breakeven needs NOV of about **₹220–270** (2–2.4× today), and that range barely moves across 15–35% quarterly order growth. A price rise that slows growth therefore doesn't change the answer.

This uses six quarters of data, so treat it as indicative. Results by scenario are in `analysis/experience_curve_results.csv`.

## Simulation in one line
With 1.5-hour jobs (CEO, Q2 FY27 call), demand bunched into peak hours keeps helper utilization at or below 50% under a 10-minute promise, even at 160 orders a day per micro-market. A 25-minute promise adds 6–12 points. See `sim/README.md` for the assumptions.

## Sources
- Urban Company Q2 FY27 Shareholders' Letter, NSE, 16 Oct 2026: https://nsearchives.nseindia.com/corporate/URBANCO_16102026160706_Urban_Company_Shareholders_Letter_Q2_FY27.pdf
- Urban Company Q2 FY27 earnings call transcript, NSE, 16 Oct 2026: https://nsearchives.nseindia.com/corporate/URBANCO_17102026193006_Urban_Company_Transcript_16102026.pdf

Quarterly figures are reported and unaudited.

## Limits
- **Projections and the simulation's inputs are assumptions.** The base-case levers, the demand shape, micro-market sizes and travel time are mine, not Urban Company data.
- **Order growth and NOV are modelled independently.** In reality they are linked: raising prices would likely slow orders.
- **No cohort, city or micro-market data is disclosed.** So mature and newly launched areas cannot be separated.

## Run it
```
pip install openpyxl numpy matplotlib
python sim/simulate.py        # run from inside sim/
python model/build_model.py   # rebuilds the workbook (formulas recalculate when opened in Excel)
```

*Ritika Jaiswal · December 2026*
