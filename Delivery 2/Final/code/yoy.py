"""Slide 'January-February 2016 vs 2017' (UK, Resort Hotel): the three metrics of slides 3, 5 and 6, one chart each.
Completed = not cancelled; cancelled includes no-shows (counted in 0-7 days in the timing chart)."""
import sys, pandas as pd, altair as alt
sys.argv=[sys.argv[0]]
import make_charts as m
d=pd.read_csv(m.DEFAULT_DATA if m.DEFAULT_DATA.exists() else "/home/claude/cn/Delivery 1 refining/data/processed/hotel_bookings_clean.csv")
r=d[(d.hotel=="Resort Hotel")&d.arrival_date_month.isin(["January","February"])&d.arrival_date_year.isin([2016,2017])].copy()
r["gn"]=r.total_guests*r.total_nights
TOP10=["PRT","GBR","FRA","ESP","DEU","IRL","ITA","BEL","NLD","USA"]
YC=alt.Scale(domain=["2016","2017"],range=[m.SKY,m.CORAL])
rows_a=[];rows_b=[];rows_c=[]
for y in (2016,2017):
    x=r[r.arrival_date_year==y]; uk=x[x.country=="GBR"]; ok=uk[uk.is_canceled==0]
    rows_a+= [("Bookings",str(y),len(ok)),("Guest nights",str(y),int(ok.gn.sum()))]
    g=x[x.country.isin(TOP10)].groupby("country").is_canceled.mean()*100
    rows_b+= [("UK",str(y),uk.is_canceled.mean()*100),("Top-10 avg.",str(y),g.mean())]
    c=uk[uk.is_canceled==1].copy(); ns=c.reservation_status!="Canceled"
    c["days"]=(pd.to_datetime(c.arrival_date)-pd.to_datetime(c.reservation_status_date)).dt.days; c.loc[ns,"days"]=0
    gr=pd.cut(c.days,[-1,7,30,10**6],labels=["0–7","8–30","Over 30"]).value_counts()
    for k in ["Over 30","8–30","0–7"]: rows_c.append((k,str(y),int(gr[k])))
A=pd.DataFrame(rows_a,columns=["metric","year","value"]); B=pd.DataFrame(rows_b,columns=["group","year","value"]); C=pd.DataFrame(rows_c,columns=["group","year","value"])
A.to_csv(m.HERE/"data"/"yoy_a_uk_bookings_guest_nights.csv",index=False); B.round(2).to_csv(m.HERE/"data"/"yoy_b_cancellation_rate.csv",index=False); C.to_csv(m.HERE/"data"/"yoy_c_cancellations_by_timing.csv",index=False)
print(A.to_string(index=False)); print(B.round(1).to_string(index=False)); print(C.to_string(index=False))
FS=12
def cols(df,xcol,fmt,ymax,w,h,sort=None,xoff=True,pct=False):
    base=alt.Chart(df)
    enc=dict(x=alt.X(f"{xcol}:N",sort=sort,title=None,axis=alt.Axis(labelFontSize=FS,labelAngle=0,labelPadding=6,labelLimit=80)),
             y=alt.Y("value:Q",axis=None,scale=alt.Scale(domain=[0,ymax])),
             color=alt.Color("year:N",scale=YC,legend=None))
    if xoff: enc["xOffset"]=alt.XOffset("year:N")
    bars=base.mark_bar(cornerRadiusEnd=3).encode(**enc)
    txt=base.mark_text(dy=-6,fontSize=FS,fontWeight="bold",font=m.FONT,color=m.INK).encode(
        x=enc["x"],y="value:Q",text=(alt.Text("lab:N") if pct else alt.Text("value:Q",format=fmt)),**({"xOffset":alt.XOffset("year:N")} if xoff else {}))
    if pct: txt=txt.transform_calculate(lab="format(datum.value, '.1f') + '%'")
    return (bars+txt).properties(width=w,height=h)
def save(ch,name,w,h):
    path=m.HERE/"images"/name
    st=(ch.properties(padding={"left":4,"right":4,"top":14,"bottom":4}).configure_view(stroke=None)
        .configure_axis(labelFont=m.FONT,titleFont=m.FONT,labelColor=m.INK,titleColor=m.INK,domain=False,ticks=False,grid=False)
        .configure_title(font=m.FONT,color=m.INK).configure_legend(disable=True).configure(background="rgba(0,0,0,0)",view=alt.ViewConfig(stroke=None)))
    st.save(str(path),scale_factor=3); print(name)
# A: two small column charts
a1=cols(A[A.metric=="Bookings"],"year",",.0f",520,90,150,xoff=False).properties(title=alt.TitleParams("Bookings",fontSize=FS,font=m.FONT,color=m.MUTE,anchor="middle"))
a2=cols(A[A.metric=="Guest nights"],"year",",.0f",4800,90,150,xoff=False).properties(title=alt.TitleParams("Guest nights",fontSize=FS,font=m.FONT,color=m.MUTE,anchor="middle"))
save(alt.hconcat(a1,a2,spacing=34),"yoy_a_uk_bookings_guest_nights.png",2.6,1.9)
save(cols(B,"group",".1f",24,230,150,sort=["UK","Top-10 avg."],pct=True),"yoy_b_cancellation_rate.png",2.6,1.9)
save(cols(C,"group","d",42,230,150,sort=["Over 30","8–30","0–7"]),"yoy_c_cancellations_by_timing.png",2.6,1.9)
