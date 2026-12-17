"""Slide 7, second card: completed bookings and guest nights, UK vs Portugal, January-February 2017, Resort Hotel."""
import sys, pandas as pd, altair as alt
sys.argv=[sys.argv[0]]
import make_charts as m
d=pd.read_csv(m.DEFAULT_DATA if m.DEFAULT_DATA.exists() else "/home/claude/cn/Delivery 1 refining/data/processed/hotel_bookings_clean.csv")
r=d[(d.hotel=="Resort Hotel")&d.arrival_date_month.isin(["January","February"])&(d.arrival_date_year==2017)&(d.is_canceled==0)].copy()
r["gn"]=r.total_guests*r.total_nights
rows=[]
for code,name in (("GBR","UK"),("PRT","Portugal")):
    x=r[r.country==code]; rows+=[("Bookings",name,len(x)),("Guest nights",name,int(x.gn.sum()))]
    print(name,len(x),int(x.gn.sum()),'median stay',x.total_nights.median(),'mean',round(x.total_nights.mean(),2),'nights per booking',round(x.gn.sum()/len(x),2))
A=pd.DataFrame(rows,columns=["metric","country","value"]); A.to_csv(m.HERE/"data"/"uk_vs_portugal_2017_bookings_guest_nights.csv",index=False)
SC=alt.Scale(domain=["UK","Portugal"],range=[m.CORAL,m.GREY]); FS=12
def col(metric,ymax):
    x=A[A.metric==metric]
    base=alt.Chart(x)
    bars=base.mark_bar(cornerRadiusEnd=3).encode(x=alt.X("country:N",sort=["UK","Portugal"],title=None,axis=alt.Axis(labelFontSize=FS,labelAngle=0,labelPadding=6)),
        y=alt.Y("value:Q",axis=None,scale=alt.Scale(domain=[0,ymax])),color=alt.Color("country:N",scale=SC,legend=None))
    txt=base.mark_text(dy=-6,fontSize=FS,fontWeight="bold",font=m.FONT,color=m.INK).encode(x=alt.X("country:N",sort=["UK","Portugal"]),y="value:Q",text=alt.Text("value:Q",format=",.0f"))
    return (bars+txt).properties(width=90,height=150,title=alt.TitleParams(metric,fontSize=FS,font=m.FONT,color=m.MUTE,anchor="middle"))
ch=(alt.hconcat(col("Bookings",1250),col("Guest nights",4800),spacing=34).properties(padding={"left":4,"right":4,"top":14,"bottom":4})
    .configure(background="rgba(0,0,0,0)",view=alt.ViewConfig(stroke=None),
               axis=alt.AxisConfig(labelFont=m.FONT,labelColor=m.INK,domain=False,ticks=False,grid=False),
               title=alt.TitleConfig(font=m.FONT,color=m.INK),legend=alt.LegendConfig(disable=True)))
ch.save(str(m.HERE/"images"/"uk_vs_portugal_2017_bookings_guest_nights.png"),scale_factor=3)
