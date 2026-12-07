# InstaHelp micro-market simulation

**Question:** to keep a 10-minute (or 25-minute) arrival promise in one micro-market, how many helpers must be on shift, and how much of their time is left idle?

## How it works
- Orders arrive at random through a 14-hour day (7 AM to 9 PM).
- Each order goes to the helper who can reach the home soonest.
- If no helper can arrive within the promise, the order is missed, because the customer cancels or books elsewhere. This covers the "customers don't wait forever" problem that plain Erlang-C ignores.
- The script finds the fewest helpers that keep 90% of orders on time. It then reports their utilization: busy hours divided by on-shift hours.
- Each setting is simulated over 60 days.

## Inputs

| Input | Value | Basis |
|---|---|---|
| Job length | 1.5 hours | **Source:** Urban Company CEO, Q2 FY27 earnings call |
| Operating day | 7 AM to 9 PM | Assumption |
| Peak hours | 7–9 AM and 6–8 PM | Assumption |
| Demand scenarios | Flat, 50% in peak, 70% in peak | Assumption |
| Orders per micro-market per day | 40, 80, 160 | Assumption |
| Travel time | 4–9 minutes | Assumption |
| On-time target | 90% | Assumption |

## Limits (put these on the methods slide)
- **Everyone works the full day.** Helpers are on shift all day, so splitting shifts around the peaks would raise utilization. The CEO describes payouts "for every utilized hour" to gig workers. If idle time is truly unpaid, low utilization hurts helper earnings and retention more than it hurts Urban Company's P&L.
- **Micro-markets are separate.** Neighbouring micro-markets don't share helpers.
- **Fixed job length.** Every job takes exactly 1.5 hours, travel time is random, and helpers take no breaks.
- **Nothing is fitted to real data.** The demand curve and micro-market size are not from Urban Company data. They are scenarios.

## Outputs
- `results.csv`: minimum helpers, on-time share, utilization, idle hours per busy hour, and orders per helper per day for each setting.
- `utilization_chart.png`: utilization by demand shape and promise, for each micro-market size.

## Linking to the Excel model
`idle_hours_per_busy_hour` is the input for **Sensitivity > "Paid idle time as % of utilized time"**, if you assume idle time is paid.

## Run it
```
pip install numpy matplotlib
python simulate.py
```
