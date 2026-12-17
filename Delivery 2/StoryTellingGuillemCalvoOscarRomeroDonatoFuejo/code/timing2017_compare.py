"""Slide 6b: timing of cancellations, UK vs Portugal, Resort Hotel, arrivals January-August 2017 (all 2017 data).
No-shows are counted in 0-7 days. Same colours as the 2016 UK donut."""
import sys, pandas as pd, altair as alt
sys.argv=[sys.argv[0]]
import make_charts as m
YELLOW="#F8D66D"
d=pd.read_csv(m.DEFAULT_DATA if m.DEFAULT_DATA.exists() else "/home/claude/cn/Delivery 1 refining/data/processed/hotel_bookings_clean.csv")
r=d[(d.hotel=="Resort Hotel")&(d.arrival_date_year==2017)]
rows=[]
for code,name in (("GBR","United Kingdom"),("PRT","Portugal")):
    k=r[(r.country==code)&(r.is_canceled==1)].copy(); ns=k.reservation_status!="Canceled"
    k["days"]=(pd.to_datetime(k.arrival_date)-pd.to_datetime(k.reservation_status_date)).dt.days; k.loc[ns,"days"]=0
    g=pd.cut(k.days,[-1,7,30,10**6],labels=["0–7 days","8–30 days","Over 30 days"]).value_counts()
    for i,(lab) in enumerate(["Over 30 days","8–30 days","0–7 days"]):
        rows.append((name,lab,int(g[lab]),g[lab]/len(k)*100,len(k),i))
t=pd.DataFrame(rows,columns=["country","group","cancellations","pct","total","order"])
t.round(2).to_csv(m.HERE/"data"/"timing2017_uk_vs_portugal.csv",index=False); print(t.round(1).to_string(index=False))
labels=["Over 30 days","8–30 days","0–7 days"]
def donut(name,legend):
    x=t[t.country==name]
    arc=alt.Chart(x).mark_arc(innerRadius=42,outerRadius=78,stroke="white",strokeWidth=2).encode(
        theta=alt.Theta("cancellations:Q",stack=True),order=alt.Order("order:Q"),
        color=alt.Color("group:N",sort=labels,scale=alt.Scale(domain=labels,range=[m.SKY,YELLOW,m.CORAL]),
            legend=alt.Legend(orient="right",title=None,labelFontSize=13,labelFont=m.FONT,labelColor=m.INK,symbolType="square",symbolSize=200,rowPadding=8) ))
    xx=x.assign(p=x.pct.round(0).astype(int).astype(str)+"%")
    mk=lambda d_,rad: alt.Chart(d_).mark_text(radius=rad,fontSize=12,fontWeight="bold",font=m.FONT,color=m.INK).encode(
        theta=alt.Theta("cancellations:Q",stack=True),order=alt.Order("order:Q"),text="p:N")
    lab=mk(xx,60).transform_filter("datum.pct >= 8")+mk(xx,92).transform_filter("datum.pct < 8")
    centre=alt.Chart(pd.DataFrame({"t":[f"{int(x.total.iloc[0]):,}"]})).mark_text(font=m.FONT,fontWeight="bold",fontSize=22,color=m.INK,dy=-6).encode(text="t:N")
    sub=alt.Chart(pd.DataFrame({"s":["cancellations"]})).mark_text(font=m.FONT,fontSize=10,color=m.MUTE,dy=12).encode(text="s:N")
    return (arc+lab+centre+sub).properties(width=156,height=156)
ch=alt.hconcat(donut("United Kingdom",True),donut("Portugal",True),spacing=10).resolve_legend(color='shared').configure_view(stroke=None).configure(background="rgba(0,0,0,0)",view=alt.ViewConfig(stroke=None))
ch.properties(padding={"left":4,"right":4,"top":4,"bottom":4}).save(str(m.HERE/"images"/"chart6b_timing_2017_uk_vs_portugal.png"),scale_factor=3)
