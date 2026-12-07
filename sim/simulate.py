"""
InstaHelp micro-market simulation: how many helpers does one micro-market need to
keep an arrival promise (10 or 25 minutes), and what utilization does that leave?

Every number below is either from Urban Company's Q2 FY27 earnings call (marked SOURCE)
or a stated ASSUMPTION. Change the assumptions at the top and re-run.

Run:  python simulate.py           (writes results.csv and utilization_chart.png)
"""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------------- inputs ----------------
JOB_HOURS = 1.5            # SOURCE: CEO, Q2 FY27 call: "the average order is about one-and-a-half hours"
OPEN_HOUR, CLOSE_HOUR = 7, 21          # ASSUMPTION: 14-hour operating day
PEAK_WINDOWS = [(7, 9), (18, 20)]      # ASSUMPTION: 4 peak hours, morning and evening
TRAVEL_MIN = (4, 9)        # ASSUMPTION: travel time to the home, uniform minutes, inside a dense micro-market
SLA_OPTIONS = [10, 25]     # minutes from booking to arrival
PEAK_SHARES = {"Flat": None, "50% in peak": 0.50, "70% in peak": 0.70}   # ASSUMPTION scenarios
ORDERS_PER_DAY = [40, 80, 160]          # ASSUMPTION: orders per micro-market per day
TARGET_ON_TIME = 0.90      # ASSUMPTION: share of orders that must arrive within the promise
DAYS = 60                  # simulated days per setting
SEED = 7

HOURS = CLOSE_HOUR - OPEN_HOUR


def hourly_weights(peak_share):
    """Share of daily orders in each operating hour."""
    peak_hours = [h for a, b in PEAK_WINDOWS for h in range(a, b)]
    w = np.zeros(HOURS)
    if peak_share is None:
        w[:] = 1.0 / HOURS
        return w
    off = [h for h in range(OPEN_HOUR, CLOSE_HOUR) if h not in peak_hours]
    for h in peak_hours:
        w[h - OPEN_HOUR] = peak_share / len(peak_hours)
    for h in off:
        w[h - OPEN_HOUR] = (1 - peak_share) / len(off)
    return w


def simulate_day(rng, orders_per_day, weights, helpers, sla_min):
    """One day. Orders arrive (Poisson by hour). Each goes to the helper who can reach the
    home soonest. If nobody can arrive within the promise, the order counts as missed
    (the customer cancels or books elsewhere). Returns (orders, on_time, busy_hours)."""
    counts = rng.poisson(orders_per_day * weights)
    times = np.sort(np.concatenate([
        OPEN_HOUR + h + rng.random(c) for h, c in enumerate(counts)
    ]))
    free_at = np.full(helpers, float(OPEN_HOUR))
    on_time = 0
    busy = 0.0
    for t in times:
        travel = rng.uniform(*TRAVEL_MIN) / 60.0
        arrive = np.maximum(free_at, t) + travel
        k = int(np.argmin(arrive))
        if (arrive[k] - t) * 60 <= sla_min:
            on_time += 1
            free_at[k] = arrive[k] + JOB_HOURS
            busy += travel + JOB_HOURS
    return len(times), on_time, busy


def run_setting(orders_per_day, peak_label, sla_min, helpers, seed):
    rng = np.random.default_rng(seed)
    w = hourly_weights(PEAK_SHARES[peak_label])
    tot = ok = busy = 0
    for _ in range(DAYS):
        n, o, b = simulate_day(rng, orders_per_day, w, helpers, sla_min)
        tot += n; ok += o; busy += b
    return ok / max(tot, 1), busy / (helpers * HOURS * DAYS), ok / DAYS


def min_helpers(orders_per_day, peak_label, sla_min, seed):
    for h in range(1, 400):
        on_time, util, served = run_setting(orders_per_day, peak_label, sla_min, h, seed)
        if on_time >= TARGET_ON_TIME:
            return h, on_time, util, served
    raise RuntimeError("no helper count met the target")


def main():
    rows = []
    for opd in ORDERS_PER_DAY:
        for pl in PEAK_SHARES:
            for sla in SLA_OPTIONS:
                h, ot, util, served = min_helpers(opd, pl, sla, SEED)
                rows.append({
                    "orders_per_day": opd, "demand": pl, "sla_min": sla,
                    "min_helpers": h, "on_time_share": round(ot, 3),
                    "utilization": round(util, 3),
                    "idle_hours_per_busy_hour": round((1 - util) / util, 2),
                    "orders_served_per_helper_day": round(served / h, 2),
                })
                print(rows[-1])
    with open("results.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        wr.writeheader(); wr.writerows(rows)

    fig, axes = plt.subplots(1, len(ORDERS_PER_DAY), figsize=(13, 4.2), sharey=True)
    labels = list(PEAK_SHARES)
    x = np.arange(len(labels))
    for ax, opd in zip(axes, ORDERS_PER_DAY):
        for i, sla in enumerate(SLA_OPTIONS):
            vals = [next(r["utilization"] for r in rows if r["orders_per_day"] == opd and r["demand"] == pl and r["sla_min"] == sla) for pl in labels]
            bars = ax.bar(x + (i - 0.5) * 0.38, vals, 0.36, label=f"{sla}-min promise",
                          color=["#C0392B", "#2E86C1"][i])
            for bx, v in zip(bars, vals):
                ax.text(bx.get_x() + bx.get_width() / 2, v + 0.01, f"{v:.0%}", ha="center", fontsize=8)
        ax.set_title(f"{opd} orders/day per micro-market", fontsize=10)
        ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Helper utilization (busy / on-shift hours)")
    axes[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0%}"))
    axes[-1].legend(frameon=False, fontsize=8)
    fig.suptitle(f"Utilization at the minimum helpers that keep {TARGET_ON_TIME:.0%} of orders on time "
                 f"(1.5-hour jobs, simulated; assumptions in simulate.py)", fontsize=10)
    fig.tight_layout()
    fig.savefig("utilization_chart.png", dpi=160)
    print("wrote results.csv and utilization_chart.png")


if __name__ == "__main__":
    main()
