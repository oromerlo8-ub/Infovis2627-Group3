"""Slide 6 variants: timing of UK cancellations, Resort Hotel, arrivals in all of 2016.
A: dated cancellations only (no-shows excluded).  B: no-shows counted in the 0-7 days group."""
import sys, pandas as pd, altair as alt
sys.argv=[sys.argv[0]]
import make_charts as m
d=pd.read_csv(m.DEFAULT_DATA if m.DEFAULT_DATA.exists() else "/home/claude/cn/Delivery 1 refining/data/processed/hotel_bookings_clean.csv")
uk=d[(d.hotel=="Resort Hotel")&(d.country=="GBR")&(d.arrival_date_year==2016)]
c=uk[uk.is_canceled==1].copy()
c["noshow"]=c.reservation_status!="Canceled"
c["days"]=(pd.to_datetime(c.arrival_date)-pd.to_datetime(c.reservation_status_date)).dt.days
print("UK bookings 2016",len(uk),"cancelled",len(c),"no-shows",int(c.noshow.sum()))
print("no-show days to arrival:",c[c.noshow].days.describe().round(1).to_dict())
def build(include_ns,fn):
    x=c if include_ns else c[~c.noshow]
    x=x.assign(group=pd.cut(x.days.where(~x.noshow,0),[-1,7,30,10**6],labels=["0–7 days","8–30 days","Over 30 days"]))
    t=x.group.value_counts().reindex(["Over 30 days","8–30 days","0–7 days"]).rename_axis("days_before_arrival").reset_index(name="cancellations")
    t["pct_of_cancellations"]=t.cancellations/t.cancellations.sum()*100
    t["total"]=len(x); t["no_shows_included"]=include_ns
    t.round(2).to_csv(m.HERE/"data"/fn.replace(".png",".csv"),index=False)
    t["kind"]=["other","other","short"]
    base=alt.Chart(t).encode(y=alt.Y("days_before_arrival:N",sort=list(t.days_before_arrival),title=None,axis=alt.Axis(labelFontSize=14,labelPadding=8)))
    bars=base.mark_bar(cornerRadiusEnd=3,size=30).encode(x=alt.X("pct_of_cancellations:Q",axis=None,scale=alt.Scale(domain=[0,62])),
        color=alt.Color("kind:N",scale=alt.Scale(domain=["other","short"],range=[m.SKY,m.CORAL]),legend=None))
    txt=base.mark_text(align="left",baseline="middle",dx=5,fontSize=16,fontWeight="bold",font=m.FONT,color=m.INK).encode(x="pct_of_cancellations:Q",text="lab:N").transform_calculate(lab="format(datum.pct_of_cancellations, '.0f') + '%'")
    m.save(bars+txt,fn,5.2,1.95)
    print(fn,"n =",len(x)); print(t.drop(columns="kind").round(1).to_string(index=False)); print("over a week:",round(t.pct_of_cancellations[:2].sum(),1)); print()
build(False,"timing2016_a_no_shows_excluded.png")
build(True,"timing2016_b_no_shows_in_0_7.png")
