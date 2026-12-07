"""
InstaHelp cost curve: does cost per order fall predictably as volume builds, and what
order value (NOV) does that imply for Urban Company's Q3 FY28 consolidated breakeven?

Data: Urban Company Q2 FY27 Shareholders' Letter (NSE, 16 Oct 2026), Q1 FY26 to Q2 FY27.
Fully loaded cost per order = NOV + Adj. EBITDA loss per order (all Adj. EBITDA costs,
spread over orders). Run: python experience_curve.py
"""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

Q = ["Q1 FY26", "Q2 FY26", "Q3 FY26", "Q4 FY26", "Q1 FY27", "Q2 FY27"]
ORDERS = np.array([72, 582, 1607, 2670, 3823, 6227.0])      # '000, reported
NOV = np.array([122, 170, 172, 150, 138, 114.0])            # Rs per order, reported
LOSS = np.array([1374, 760, 381, 447, 346, 279.0])          # Rs per order, reported
EX_IH_Q3FY28 = 84.0   # Rs Cr, ex-InstaHelp Adj. EBITDA in Q3 FY28, from the Excel base case (assumption-driven)
QUARTERS_AHEAD = 5    # Q2 FY27 -> Q3 FY28

cost = NOV + LOSS
cum = np.cumsum(ORDERS)


def fit(start):
    x, y = np.log(cum[start:]), np.log(cost[start:])
    b, a = np.polyfit(x, y, 1)
    resid = y - (a + b * x)
    r2 = 1 - (resid ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return a, b, r2


def project(a, b, growth):
    o, c = ORDERS[-1], cum[-1]
    for _ in range(QUARTERS_AHEAD):
        o *= 1 + growth
        c += o
    cost_q = np.exp(a + b * np.log(c))
    max_loss = EX_IH_Q3FY28 * 1e4 / o          # Rs per order the rest of the business can absorb
    nov_needed = cost_q - max_loss
    loss_at_today_nov = cost_q - NOV[-1]
    ih_loss_cr = loss_at_today_nov * o / 1e4
    nov_growth_q = (nov_needed / NOV[-1]) ** (1 / QUARTERS_AHEAD) - 1
    return o, cost_q, max_loss, nov_needed, loss_at_today_nov, ih_loss_cr, nov_growth_q


def main():
    fits = {"All 6 quarters": fit(0), "Last 4 quarters (after launch)": fit(2)}
    rows = []
    for name, (a, b, r2) in fits.items():
        for g in (0.15, 0.25, 0.35):
            o, cq, ml, nn, lt, ih, ng = project(a, b, g)
            rows.append({"fit": name, "cost_drop_per_doubling": round(1 - 2 ** b, 3), "r2": round(r2, 2),
                         "order_growth_qoq": g, "q3fy28_orders_000": round(o), "q3fy28_cost_per_order": round(cq),
                         "max_loss_per_order": round(ml), "nov_needed": round(nn),
                         "nov_rise_per_quarter": round(ng, 3), "loss_per_order_at_nov_114": round(lt),
                         "instahelp_loss_cr_at_nov_114": round(ih)})
    with open("experience_curve_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for r in rows:
        print(r)

    # chart: cost per order vs cumulative orders, log-log, with the fit from Q3 FY26
    a, b, r2 = fits["Last 4 quarters (after launch)"]
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.scatter(cum, cost, color="#0B1F3A", zorder=3)
    for qq, x, y in zip(Q, cum, cost):
        ax.annotate(f"{qq}\nRs {y:.0f}", (x, y), textcoords="offset points", xytext=(6, 4), fontsize=8)
    xs = np.logspace(np.log10(cum[2]), np.log10(80000), 50)
    ax.plot(xs, np.exp(a + b * np.log(xs)), color="#C8102E", lw=2,
            label=f"Fit from Q3 FY26: cost falls {1 - 2 ** b:.0%} per doubling (R² {r2:.2f})")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("Cumulative InstaHelp orders ('000, log scale)")
    ax.set_ylabel("Fully loaded cost per order (Rs, log)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=8)
    fig.tight_layout(); fig.savefig("experience_curve.png", dpi=160)


if __name__ == "__main__":
    main()
