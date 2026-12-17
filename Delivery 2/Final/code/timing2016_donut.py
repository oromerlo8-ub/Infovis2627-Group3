"""Slide 6 chart as a donut: UK cancellations by days before arrival, arrivals in 2016,
no-shows counted in 0-7 days. Colours: blue over 30 days, yellow 8-30 days, red 0-7 days."""
import sys, pandas as pd, altair as alt
sys.argv=[sys.argv[0]]
import make_charts as m
YELLOW="#F8D66D"
t=pd.read_csv(m.HERE/"data"/"timing2016_b_no_shows_in_0_7.csv")
t["pct"]=t.pct_of_cancellations
t["order"]=[0,1,2]
t["label"]=[f"{g}   {p:.0f}%" for g,p in zip(t.days_before_arrival,t.pct)]
labels=list(t.label); colours=[m.SKY,YELLOW,m.CORAL]
base=alt.Chart(t).encode(theta=alt.Theta("cancellations:Q",stack=True),
    order=alt.Order("order:Q"),
    color=alt.Color("label:N",sort=labels,scale=alt.Scale(domain=labels,range=colours),
        legend=alt.Legend(orient="right",title=None,labelFontSize=15,labelFont=m.FONT,labelColor=m.INK,symbolType="square",symbolSize=260,rowPadding=10,labelLimit=260)))
arc=base.mark_arc(innerRadius=62,outerRadius=112,stroke="white",strokeWidth=2.5)
centre=alt.Chart(pd.DataFrame({"t":[f"{int(t.total.iloc[0])}"],"s":["cancellations"]})).mark_text(font=m.FONT,fontWeight="bold",fontSize=30,color=m.INK,dy=-8).encode(text="t:N")
sub=alt.Chart(pd.DataFrame({"s":["cancellations"]})).mark_text(font=m.FONT,fontSize=12,color=m.MUTE,dy=18).encode(text="s:N")
ch=(arc+centre+sub).configure_view(stroke=None)
path=m.HERE/"images"/"chart6_uk_cancellation_timing_2016_donut.png"
ch.properties(width=240,height=240,padding={"left":4,"right":4,"top":4,"bottom":4}).save(str(path),scale_factor=3)
print(path)
