"""Plots and processed data for the "A winter break in the Algarve (mk2)" presentation.

Task 2 (Storytelling), Group 3: Guillem Calvo, Oscar Romero, Donato Fuejo.

What it does
    Reads the cleaned Delivery 1 dataset (Resort Hotel only), writes one small CSV per
    chart into data/ and one PNG per chart into images/. The images are the ones used
    in the slide deck "Winter campaign mk2 draft.pptx".

How to run (Python 3 with pandas and matplotlib)
    python make_plots.py
    python make_plots.py --data path/to/hotel_bookings_clean.csv

Definitions
    Off-season   arrivals in November, December, January and February.
    Guest nights total_guests * total_nights, summed over stays that were not cancelled.
    Revenue      adr (nightly price) * total_nights, an estimate before costs.
    UK           country code GBR.

Data source
    Antonio, de Almeida and Nunes (2019), Hotel booking demand datasets, Data in Brief.
    https://doi.org/10.1016/j.dib.2018.11.126, as cleaned in our Delivery 1.
Colours: Okabe-Ito palette, as in our Delivery 1 dashboard.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
DEFAULT_DATA = HERE.parents[2] / "Delivery 1" / "Delivery 1 refining" / "data" / "processed" / "hotel_bookings_clean.csv"

BLUE, VERM, GREY, INK, MUTE = "#0072B2", "#D55E00", "#BFC5CC", "#1A1A1A", "#5A6570"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
OFFSEASON = ["November", "December", "January", "February"]
COUNTRY_NAMES = {"PRT": "Portugal", "GBR": "United Kingdom", "ESP": "Spain",
                 "FRA": "France", "IRL": "Ireland", "DEU": "Germany"}
TOP = list(COUNTRY_NAMES)  # six largest off-season markets by guest nights

plt.rcParams.update({
    "font.family": ["Calibri", "Carlito", "DejaVu Sans"],
    "font.size": 12, "text.color": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
})


def load(path):
    d = pd.read_csv(path)
    r = d[d["hotel"] == "Resort Hotel"].copy()
    r["guest_nights"] = r["total_guests"] * r["total_nights"]
    r["revenue"] = r["adr"] * r["total_nights"]
    r["offseason"] = r["arrival_date_month"].isin(OFFSEASON)
    return r


def save(fig, name):
    out = HERE / "images" / name
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, dpi=220, facecolor="white")
    plt.close(fig)
    print("wrote", out.name)


def csv(df, name):
    out = HERE / "data" / name
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)


# ---------------------------------------------------------------- chart 1
def chart_months(r):
    nc = r[(r["is_canceled"] == 0) & (r["arrival_date_year"] == 2016)]
    m = nc.groupby("arrival_date_month")["guest_nights"].sum().reindex(MONTHS)
    csv(m.rename("guest_nights").reset_index().rename(columns={"arrival_date_month": "month"}),
        "chart1_guest_nights_by_month_2016.csv")
    colours = [VERM if mo == "January" else BLUE if mo in OFFSEASON else GREY for mo in MONTHS]
    fig, ax = plt.subplots(figsize=(9.0, 3.25))
    bars = ax.bar([mo[:3] for mo in MONTHS], m.values, color=colours, width=0.7)
    for b, v in zip(bars, m.values):
        ax.text(b.get_x() + b.get_width() / 2, v + 200, f"{v:,.0f}", ha="center", va="bottom", fontsize=12)
    ax.set_yticks([]); ax.set_ylim(0, m.max() * 1.12)
    ax.tick_params(axis="x", length=0, labelsize=12)
    fig.tight_layout(pad=0.4)
    save(fig, "chart1_guest_nights_by_month.png")
    print("  Jan / Aug:", int(m["January"]), int(m["August"]), round(m["January"] / m["August"], 2))


# ---------------------------------------------------------------- chart 2
def chart_uk_markets(r):
    o = r[r["offseason"] & (r["is_canceled"] == 0)]
    g = o.groupby("country").agg(stays=("guest_nights", "size"), guest_nights=("guest_nights", "sum"),
                                 average_nights=("total_nights", "mean"))
    g["share_of_guest_nights_pct"] = g["guest_nights"] / g["guest_nights"].sum() * 100
    g = g.loc[TOP].reset_index()
    g["country_name"] = g["country"].map(COUNTRY_NAMES)
    csv(g.round(3), "chart2_offseason_guest_nights_and_stay_length_by_country.csv")
    names = list(g["country_name"])
    colours = [BLUE if n == "United Kingdom" else GREY for n in names]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.45), gridspec_kw={"wspace": 0.55})
    for ax, col, fmt, title, lim in [(a1, "guest_nights", "{:,.0f}", "Guest nights, November to February", 1.3),
                                      (a2, "average_nights", "{:.1f}", "Average nights per stay", 1.25)]:
        y = range(len(names))
        ax.barh(y, g[col], color=colours, height=0.62)
        ax.set_yticks(list(y)); ax.set_yticklabels(names, fontsize=12); ax.invert_yaxis()
        for yi, v in zip(y, g[col]):
            ax.text(v + g[col].max() * 0.02, yi, fmt.format(v), va="center", fontsize=12)
        ax.set_xlim(0, g[col].max() * lim); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.set_title(title, loc="left", fontsize=14, fontweight="bold", pad=8)
    fig.subplots_adjust(left=0.13, right=0.98, top=0.88, bottom=0.03)
    save(fig, "chart2_uk_market_and_stay_length.png")
    uk = g[g["country"] == "GBR"].iloc[0]
    print("  UK share of off-season guest nights: %.1f%%, average stay %.1f nights" % (uk.share_of_guest_nights_pct, uk.average_nights))


# ---------------------------------------------------------------- chart 3
def chart_lead_time(r):
    o = r[r["offseason"]]
    g = o[o["country"].isin(TOP)].groupby("country").agg(
        bookings=("lead_time", "size"), median_days_ahead=("lead_time", "median"),
        share_booked_over_30_days_pct=("lead_time", lambda s: (s > 30).mean() * 100)).reset_index()
    g["country_name"] = g["country"].map(COUNTRY_NAMES)
    g = g.sort_values("median_days_ahead", ascending=False)
    csv(g.round(2), "chart3_lead_time_by_country.csv")
    colours = [BLUE if c == "GBR" else GREY for c in g["country"]]
    fig, ax = plt.subplots(figsize=(5.8, 3.15))
    y = range(len(g))
    ax.barh(y, g["median_days_ahead"], color=colours, height=0.62)
    ax.set_yticks(list(y)); ax.set_yticklabels(g["country_name"], fontsize=12); ax.invert_yaxis()
    for yi, v in zip(y, g["median_days_ahead"]):
        ax.text(v + 0.8, yi, f"{v:.0f}", va="center", fontsize=12)
    ax.set_xlim(0, g["median_days_ahead"].max() * 1.15); ax.set_xticks([]); ax.tick_params(axis="y", length=0); ax.spines["bottom"].set_visible(False)
    fig.subplots_adjust(left=0.24, right=0.98, top=0.98, bottom=0.03)
    save(fig, "chart3_median_days_booked_ahead.png")
    uk = g[g["country"] == "GBR"].iloc[0]
    print("  UK median days ahead: %d, booked over 30 days ahead: %.1f%% of %d bookings" % (uk.median_days_ahead, uk.share_booked_over_30_days_pct, uk.bookings))


# ---------------------------------------------------------------- chart 4
def chart_cancellations(r):
    o = r[r["offseason"]].copy()
    o["lead_group"] = pd.cut(o["lead_time"], [-1, 30, 90, 100000], labels=["0–30 days", "31–90 days", "Over 90 days"])
    o["group"] = o["country"].eq("GBR").map({True: "United Kingdom", False: "All other guests"})
    t = o.groupby(["group", "lead_group"], observed=True)["is_canceled"].agg(bookings="size", cancelled="sum", cancel_rate="mean").reset_index()
    csv(t.round(4), "chart4_cancellation_rate_by_lead_time.csv")
    overall = o.groupby("group")["is_canceled"].agg(bookings="size", cancel_rate="mean").reset_index()
    csv(overall.round(4), "chart4_cancellation_rate_overall.csv")
    labels = ["0–30 days", "31–90 days", "Over 90 days"]
    fig, ax = plt.subplots(figsize=(5.9, 3.15))
    w = 0.38
    for i, (grp, col) in enumerate([("United Kingdom", BLUE), ("All other guests", GREY)]):
        v = [t[(t["group"] == grp) & (t["lead_group"] == l)]["cancel_rate"].iloc[0] for l in labels]
        xs = [k + (i - 0.5) * w for k in range(3)]
        bars = ax.bar(xs, v, width=w, color=col, label=grp)
        for b, val in zip(bars, v):
            ax.text(b.get_x() + b.get_width() / 2, val + 0.012, f"{val:.0%}", ha="center", va="bottom", fontsize=12)
    ax.set_xticks(range(3)); ax.set_xticklabels(labels, fontsize=12); ax.tick_params(axis="x", length=0)
    ax.set_yticks([]); ax.set_ylim(0, 0.66)
    ax.legend(loc="upper left", frameon=False, fontsize=12)
    fig.tight_layout(pad=0.4)
    save(fig, "chart4_cancellation_rate_by_lead_time.png")
    print(overall.round(3).to_string(index=False))


# ---------------------------------------------------------------- numbers for slide 7
def money(r):
    u = r[r["offseason"] & (r["country"] == "GBR")]
    kept, lost = u[u["is_canceled"] == 0], u[u["is_canceled"] == 1]
    early = lost[lost["lead_time"] > 30]
    out = pd.DataFrame([
        ("uk_bookings_off_season", len(u)),
        ("uk_cancelled_bookings", len(lost)),
        ("uk_revenue_of_stays_that_took_place_eur", kept["revenue"].sum()),
        ("uk_revenue_of_cancelled_bookings_eur", lost["revenue"].sum()),
        ("cancelled_as_pct_of_realised_revenue", lost["revenue"].sum() / kept["revenue"].sum() * 100),
        ("cancellations_made_over_30_days_ahead", len(early)),
        ("first_night_fee_on_those_eur", early["adr"].sum()),
        ("half_of_stay_fee_on_those_eur", early["revenue"].sum() * 0.5),
        ("uk_non_refundable_bookings", int((u["deposit_type"] == "Non Refund").sum())),
    ], columns=["measure", "value"])
    csv(out.round(2), "slide7_cancellation_cost_and_fee_scenarios.csv")
    print(out.round(1).to_string(index=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(DEFAULT_DATA))
    r = load(ap.parse_args().data)
    print("Resort Hotel rows:", len(r))
    chart_months(r)
    chart_uk_markets(r)
    chart_lead_time(r)
    chart_cancellations(r)
    money(r)
