"""Vega-Altair charts for the deck "Winter campaign mk3" (business template).

Task 2 (Storytelling), Group 3: Guillem Calvo, Oscar Romero, Donato Fuejo.

Reads the cleaned Delivery 1 dataset (Resort Hotel only), writes one processed CSV per
chart to data/ and one PNG per chart to images/. The PNGs are the pictures used in the deck.

Run (Python 3 with pandas, altair and vl-convert-python):
    python make_charts.py
    python make_charts.py --data path/to/hotel_bookings_clean.csv

Definitions
  Guest nights  total_guests * total_nights of stays that were not cancelled (is_canceled = 0),
                counted in the arrival month.
  Completed booking  a booking that was not cancelled.
  Cancelled     is_canceled = 1 (this includes no-shows, as in Delivery 1).
  Period        January and February of 2016 and 2017 (the dataset has no January/February 2015).
Data: Antonio, de Almeida and Nunes (2019), Hotel booking demand datasets, Data in Brief,
      https://doi.org/10.1016/j.dib.2018.11.126, as cleaned in our Delivery 1.
"""
import argparse
from pathlib import Path

import altair as alt
import pandas as pd

HERE = Path(__file__).resolve().parent
DEFAULT_DATA = HERE.parents[2] / "Delivery 1" / "Delivery 1 refining" / "data" / "processed" / "hotel_bookings_clean.csv"

# Colours taken from Template_Business.pptx
CORAL, SKY, GREY, INK, MUTE = "#E6485C", "#9AD1F0", "#D6D9DE", "#292B2E", "#6B7075"
FONT = "Inter"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
COUNTRY = {"PRT": "Portugal", "GBR": "United Kingdom", "ESP": "Spain", "FRA": "France", "IRL": "Ireland",
           "ITA": "Italy", "DEU": "Germany", "NLD": "Netherlands", "POL": "Poland", "BRA": "Brazil"}


def style(chart):
    return (chart.configure_view(stroke=None)
            .configure_axis(labelFont=FONT, titleFont=FONT, labelColor=INK, titleColor=INK, domain=False, ticks=False, grid=False)
            .configure_title(font=FONT, color=INK)
            .configure_legend(disable=True))


def save(chart, name, w_in, h_in):
    path = HERE / "images" / name
    path.parent.mkdir(exist_ok=True)
    style(chart.properties(width=int(w_in * 96), height=int(h_in * 96), padding={"left": 4, "right": 4, "top": 4, "bottom": 4})
          ).save(str(path), scale_factor=3)
    print("wrote", name)


def csv(df, name):
    out = HERE / "data" / name
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)


def labels(base, fmt, dx=4, size=14):
    return base.mark_text(align="left", baseline="middle", dx=dx, fontSize=size, font=FONT, color=INK).encode(text=alt.Text("value:Q", format=fmt))


# --------------------------------------------------------------- slide 2
def chart_months(r):
    nc = r[(r.is_canceled == 0) & (r.arrival_date_year == 2016)]
    m = nc.groupby("arrival_date_month").guest_nights.sum().reindex(MONTHS).reset_index()
    m.columns = ["month", "guest_nights"]
    m["short"] = m.month.str[:3]
    m["pct_of_august"] = (m.guest_nights / m.loc[m.month == "August", "guest_nights"].iloc[0] * 100).round(1)
    csv(m, "chart2_guest_nights_by_month_2016.csv")
    m["quiet"] = m.month.isin(["January", "February"])
    base = alt.Chart(m).encode(x=alt.X("short:N", sort=list(m.short), title=None, axis=alt.Axis(labelFontSize=12, labelPadding=6, labelAngle=0)))
    bars = base.mark_bar(cornerRadiusTopLeft=3, cornerRadiusTopRight=3).encode(
        y=alt.Y("guest_nights:Q", axis=None, scale=alt.Scale(domain=[0, 14800])),
        color=alt.condition("datum.quiet", alt.value(CORAL), alt.value(GREY)))
    txt = base.mark_text(baseline="bottom", dy=-4, fontSize=12, font=FONT, color=INK).encode(
        y="guest_nights:Q", text=alt.Text("guest_nights:Q", format=","))
    save(bars + txt, "chart2_guest_nights_by_month.png", 4.7, 3.0)
    jan, aug = m.guest_nights.iloc[0], m.guest_nights.iloc[7]
    print("  January / August = %.1f%%" % (jan / aug * 100))


# --------------------------------------------------------------- slide 3
def chart_share(r):
    a = r[r.arrival_date_month.isin(["January", "February"]) & (r.arrival_date_year == 2016) & (r.is_canceled == 0)]
    rows = []
    for c, name in (("GBR", "United Kingdom"), ("PRT", "Portugal")):
        x = a[a.country == c]
        rows.append((name, len(x), len(x) / len(a) * 100, x.guest_nights.sum(), x.guest_nights.sum() / a.guest_nights.sum() * 100,
                     x.total_nights.median()))
    t = pd.DataFrame(rows, columns=["country", "completed_bookings", "pct_of_bookings", "guest_nights", "pct_of_guest_nights", "median_nights"])
    t["all_completed_bookings"], t["all_guest_nights"] = len(a), a.guest_nights.sum()
    csv(t.round(2), "chart3_bookings_and_guest_nights_jan_feb_2016.csv")
    long = pd.concat([
        t[["country", "completed_bookings"]].rename(columns={"completed_bookings": "value"}).assign(panel="Completed bookings"),
        t[["country", "guest_nights"]].rename(columns={"guest_nights": "value"}).assign(panel="Guest nights")])
    long["top"] = long.panel.map({"Completed bookings": 1250, "Guest nights": 3800})
    base = alt.Chart(long).encode(
        y=alt.Y("country:N", sort=["United Kingdom", "Portugal"], title=None, axis=alt.Axis(labelFontSize=14, labelPadding=8)))
    bars = base.mark_bar(cornerRadiusEnd=3, size=30).encode(
        x=alt.X("value:Q", axis=None, scale=alt.Scale(domain=[0, 3800])),
        color=alt.condition("datum.country == 'United Kingdom'", alt.value(CORAL), alt.value(SKY)))
    txt = base.mark_text(align="left", baseline="middle", dx=5, fontSize=15, fontWeight="bold", font=FONT, color=INK).encode(
        x="value:Q", text=alt.Text("value:Q", format=","))
    def panel(name, top):
        d = long[long.panel == name]
        b = alt.Chart(d).encode(y=alt.Y("country:N", sort=["United Kingdom", "Portugal"], title=None,
                                         axis=alt.Axis(labelFontSize=14, labelPadding=8) if name == "Completed bookings" else None))
        bars = b.mark_bar(cornerRadiusEnd=3, size=30).encode(
            x=alt.X("value:Q", axis=None, scale=alt.Scale(domain=[0, top])),
            color=alt.condition("datum.country == 'United Kingdom'", alt.value(CORAL), alt.value(SKY)))
        txt = b.mark_text(align="left", baseline="middle", dx=5, fontSize=15, fontWeight="bold", font=FONT, color=INK).encode(
            x="value:Q", text=alt.Text("value:Q", format=","))
        return alt.layer(bars, txt).properties(width=int((1.9 if name == "Completed bookings" else 2.3) * 96), height=int(1.5 * 96),
                                              title=alt.TitleParams(name, anchor="start", fontSize=15, fontWeight="bold", font=FONT, color=INK, offset=8))
    chart = alt.hconcat(panel("Completed bookings", 1250), panel("Guest nights", 3800), spacing=24)
    path = HERE / "images" / "chart3_bookings_and_guest_nights.png"
    path.parent.mkdir(exist_ok=True)
    style(chart).save(str(path), scale_factor=3)
    print("wrote chart3_bookings_and_guest_nights.png")
    print(t.round(1).to_string(index=False))


# --------------------------------------------------------------- slide 5
def chart_countries(r):
    jf = r[r.arrival_date_month.isin(["January", "February"]) & r.arrival_date_year.isin([2016, 2017])]
    g = jf.groupby("country").agg(bookings=("is_canceled", "size"), guests=("total_guests", "sum"), cancelled=("is_canceled", "sum"))
    g["pct_of_hotel_guests"] = g.guests / g.guests.sum() * 100
    g["cancellation_rate_pct"] = g.cancelled / g.bookings * 100
    big = g[(g.pct_of_hotel_guests >= 1) & g.index.isin(COUNTRY)].copy()   # "Unknown" is not a country
    big["country"] = big.index.map(COUNTRY)
    csv(big.sort_values("cancellation_rate_pct", ascending=False).round(2).reset_index(drop=True), "chart5_cancellation_rate_by_country_jan_feb_2016_2017.csv")
    s = big.sort_values("cancellation_rate_pct")
    median = s.cancellation_rate_pct.median()
    uk = s.loc["GBR"]
    lows = s.drop(index="GBR").head(2) if s.index[0] == "GBR" else s.head(2)
    pick = [("Highest: " + s.iloc[-1].country, s.iloc[-1].cancellation_rate_pct, "other"),
            ("Median of %d countries" % len(s), median, "median"),
            ("United Kingdom", uk.cancellation_rate_pct, "uk"),
            ("2nd lowest: " + s.iloc[1].country, s.iloc[1].cancellation_rate_pct, "other"),
            ("Lowest: " + s.iloc[0].country, s.iloc[0].cancellation_rate_pct, "other")]
    d = pd.DataFrame(pick, columns=["label", "value", "kind"])
    d["order"] = range(len(d))
    csv(d.round(2), "chart5_uk_vs_highest_median_lowest.csv")
    base = alt.Chart(d).encode(y=alt.Y("label:N", sort=list(d.label), title=None, axis=alt.Axis(labelFontSize=13, labelLimit=240, labelPadding=8)))
    bars = base.mark_bar(cornerRadiusEnd=3, size=24).encode(
        x=alt.X("value:Q", axis=None, scale=alt.Scale(domain=[0, 40])),
        color=alt.Color("kind:N", scale=alt.Scale(domain=["uk", "median", "other"], range=[CORAL, SKY, GREY]), legend=None))
    txt = base.mark_text(align="left", baseline="middle", dx=5, fontSize=14, fontWeight="bold", font=FONT, color=INK).encode(
        x="value:Q", text="lab:N").transform_calculate(lab="format(datum.value, '.1f') + '%'")
    save(bars + txt, "chart5_uk_cancellations_vs_countries.png", 4.3, 2.6)
    print(s[["country", "bookings", "pct_of_hotel_guests", "cancellation_rate_pct"]].round(1).to_string())
    print("median", round(median, 1), "UK rank from lowest:", list(s.index).index("GBR") + 1, "of", len(s))


# --------------------------------------------------------------- slide 6
def chart_timing(r):
    jf = r[r.arrival_date_month.isin(["January", "February"]) & r.arrival_date_year.isin([2016, 2017]) & (r.country == "GBR")]
    c = jf[(jf.is_canceled == 1) & (jf.reservation_status == "Canceled")].copy()     # excludes no-shows
    c["days"] = (pd.to_datetime(c.arrival_date) - pd.to_datetime(c.reservation_status_date)).dt.days
    c["group"] = pd.cut(c.days, [-1, 7, 30, 10 ** 6], labels=["0–7 days", "8–30 days", "Over 30 days"])
    t = c.group.value_counts().reindex(["Over 30 days", "8–30 days", "0–7 days"]).rename_axis("days_before_arrival").reset_index(name="cancellations")
    t["pct_of_cancellations"] = t.cancellations / t.cancellations.sum() * 100
    t["no_shows_excluded"] = int(((jf.is_canceled == 1) & (jf.reservation_status != "Canceled")).sum())
    csv(t.round(2), "chart6_uk_cancellation_timing_pct_jan_feb_2016_2017.csv")
    t["kind"] = ["other", "other", "short"]
    base = alt.Chart(t).encode(y=alt.Y("days_before_arrival:N", sort=list(t.days_before_arrival), title=None, axis=alt.Axis(labelFontSize=14, labelPadding=8)))
    bars = base.mark_bar(cornerRadiusEnd=3, size=30).encode(
        x=alt.X("pct_of_cancellations:Q", axis=None, scale=alt.Scale(domain=[0, 62])),
        color=alt.Color("kind:N", scale=alt.Scale(domain=["other", "short"], range=[SKY, CORAL]), legend=None))
    txt = base.mark_text(align="left", baseline="middle", dx=5, fontSize=16, fontWeight="bold", font=FONT, color=INK).encode(
        x="pct_of_cancellations:Q", text="lab:N").transform_calculate(lab="format(datum.pct_of_cancellations, '.0f') + '%'")
    save(bars + txt, "chart6_uk_cancellation_timing.png", 5.2, 1.95)
    print(t.round(1).to_string(index=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(DEFAULT_DATA))
    d = pd.read_csv(ap.parse_args().data)
    r = d[d.hotel == "Resort Hotel"].copy()
    r["guest_nights"] = r.total_guests * r.total_nights
    chart_months(r)
    chart_share(r)
    chart_countries(r)
    chart_timing(r)
