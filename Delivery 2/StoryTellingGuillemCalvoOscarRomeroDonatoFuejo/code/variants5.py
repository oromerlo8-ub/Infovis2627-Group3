"""Slide 5 chart variants: UK cancellation rate vs top-10 countries (Resort Hotel).
Top 10 = the same ten countries as the Delivery 1 dashboard (guests of stays, both hotels, 2015-2017).
Average = unweighted mean of the 10 country cancellation rates; median = median of the same 10."""
import sys, pandas as pd, altair as alt
sys.argv=[sys.argv[0]]
import make_charts as m
d=pd.read_csv(m.DEFAULT_DATA if m.DEFAULT_DATA.exists() else "/home/claude/cn/Delivery 1 refining/data/processed/hotel_bookings_clean.csv")
r=d[d.hotel=="Resort Hotel"]
import pycountry
TOP10=["PRT","GBR","FRA","ESP","DEU","IRL","ITA","BEL","NLD","USA"]   # the dashboard's top 10 (guests of stays, both hotels, 2015-2017)
def name(c):
    x=pycountry.countries.get(alpha_3=c); return {"United Kingdom":"United Kingdom"}.get(x.name,x.name) if x else c
def build(period, stat, fn, drop=(), hide_highest=False):
    j=r[r.arrival_date_year.isin([2016,2017]) & r.arrival_date_month.isin(["January","February"])] if period=="janfeb" else r[r.arrival_date_year==2016]
    j=j[~j.country.isin(["Unknown"])]
    g=j.groupby("country").agg(bookings=("is_canceled","size"),guests=("total_guests","sum"),cancelled=("is_canceled","sum"))
    g["rate"]=g.cancelled/g.bookings*100
    top=g.loc[[c for c in TOP10 if c not in drop]].copy()
    top["name"]=[name(c) for c in top.index]
    s=top.sort_values("rate")
    val=s.rate.mean() if stat=="Average" else s.rate.median()
    uk=s.loc["GBR"]; others=s.drop(index="GBR")
    rows=[("Highest: "+others.iloc[-1]["name"],others.iloc[-1].rate,"other"),
          (f"{stat}"+(", top 10 excl. Portugal" if drop else " of top 10"),val,"stat"),
          ("United Kingdom",uk.rate,"uk"),
          ("2nd lowest: "+others.iloc[1]["name"],others.iloc[1].rate,"other"),
          ("Lowest: "+others.iloc[0]["name"],others.iloc[0].rate,"other")]
    ukrank=list(s.index).index("GBR")+1
    if hide_highest: rows=rows[1:]
    dd=pd.DataFrame(rows,columns=["label","value","kind"])
    # keep the displayed order by value
    dd=dd.sort_values("value",ascending=False).reset_index(drop=True)
    base=alt.Chart(dd).encode(y=alt.Y("label:N",sort=list(dd.label),title=None,axis=alt.Axis(labelFontSize=13,labelLimit=240,labelPadding=8)))
    bars=base.mark_bar(cornerRadiusEnd=3,size=24).encode(x=alt.X("value:Q",axis=None,scale=alt.Scale(domain=[0,max(40,dd.value.max()*1.3)])),
        color=alt.Color("kind:N",scale=alt.Scale(domain=["uk","stat","other"],range=[m.CORAL,m.SKY,m.GREY]),legend=None))
    txt=base.mark_text(align="left",baseline="middle",dx=5,fontSize=14,fontWeight="bold",font=m.FONT,color=m.INK).encode(x="value:Q",text="lab:N").transform_calculate(lab="format(datum.value, '.1f') + '%'")
    m.save(bars+txt,fn,4.3,2.6)
    top["rate"]=top.rate.round(1); top.reset_index().sort_values("rate").to_csv(m.HERE/"data"/fn.replace(".png",".csv"),index=False)
    print(fn,period,stat,"| UK rank from lowest",ukrank,"of",len(s),"| bookings",int(top.bookings.sum()))
    print(s[["name","bookings","guests","rate"]].round(1).to_string()); print(dd.round(1).to_string(index=False)); print()
build("2016","Average","variant5_2016_average_no_portugal.png",drop=("PRT",))
build("2016","Average","variant6_2016_average_no_highest.png",hide_highest=True)
build("janfeb","Average","variant1_janfeb_average.png")
build("janfeb","Median","variant2_janfeb_median.png")
build("2016","Average","variant3_2016_average.png")
build("2016","Median","variant4_2016_median.png")
