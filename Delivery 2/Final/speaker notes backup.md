## Slide 1

1 · Four nights in the Algarve | 0:00–0:30 | Presenter 1

[Look at the audience before turning to the picture.]

When you picture the Algarve, what month comes to mind?

[Pause for two seconds.]

For most of us, it's probably July or August. But imagine you're running this resort in January. How do you give someone a reason to come then?

We think the answer could be four nights, one village festival and a particular group of visitors. Let's start with the calendar.

References and background
Presenter: Natalia, tourism observatory analyst. Objective: secure approval to prepare one controlled pilot. The resort general manager decides whether to proceed. Marketing and revenue leads assess demand, availability and cost.
Cover photograph of the original deck: Praia da Marinha, Tobi 87, cropped, CC BY-SA 3.0. Illustrations: Template_Business.pptx.

## Slide 2

2 · The quiet months | 0:30–1:15 | Presenter 1

[Point to the two coral bars, then to August.]

These are guest nights at our resort in 2016, the only full year in our data. Think of a couple staying four nights. Together, they account for eight guest nights.

Guests arriving in January accounted for about 3,400 guest nights. In August, that number rose to over 13,000: January had about a quarter, 26 percent, of August. February was our second quietest month.

We still need to check how many rooms the resort opens in winter. But if we have rooms to sell, who should we invite?

References and background
Group 3, Delivery 1 refined hotel_bookings_clean.csv. Resort Hotel. Antonio, de Almeida and Nunes (2019), Hotel booking demand datasets. https://doi.org/10.1016/j.dib.2018.11.126
Charts: Vega-Altair, code in the 'code' folder.
Sum total_guests x total_nights where is_canceled = 0, grouped by arrival month, 2016. January 3,449 / August 13,136 = 26.3%, i.e. 73.7% below August. Repeated rows retained in line with Delivery 1 because booking IDs are unavailable.

## Slide 3

3 · The market surprise | 1:15–2:10 | Presenter 1

[Point to the left chart. Give the audience time to compare.]

If you were choosing a market based on bookings alone, which country would you pick?

Portugal looks like the obvious choice. In January and February 2016, there were 963 completed Portuguese bookings, against 214 from the UK.

[Move to the right chart.]

Now look at guest nights. The gap almost closes: 2,162 guest nights for the UK against 2,970 for Portugal, from less than a quarter of the bookings. The reason is the length of stay: the median UK stay was four nights, compared with one for Portuguese guests.

Portugal still led on guest nights that winter, so the UK is a candidate, not a certainty. But the four-night UK median held in both years.

[Turn to Presenter 2.]

So what would make a couple in Manchester choose those four nights with us?

References and background
Group 3, Delivery 1 refined hotel_bookings_clean.csv. Resort Hotel. Antonio, de Almeida and Nunes (2019), Hotel booking demand datasets. https://doi.org/10.1016/j.dib.2018.11.126
Charts: Vega-Altair, code in the 'code' folder.
Non-cancelled bookings, arrivals in January and February 2016. UK 214 bookings, 2,162 guest nights, median 4 nights. Portugal 963 bookings, 2,970 guest nights, median 1 night. In 2017 the UK had more guest nights than Portugal (4,052 vs 3,344) and the medians were the same.

## Slide 4

4 · A winter weekend in Querença | 2:10–4:10 | Presenter 2

[The music starts when this slide appears. Let it play for five seconds. Speak slowly, facing the audience.]

Imagine it's January. You're at home in Manchester, looking for a short break. You've found a few places you'd like to visit. Then you see an invitation.

Four nights in the Algarve. A Saturday evening of live Fado. And on Sunday, a village festival.

[Pause. Point to Culture.]

You arrive on Thursday. On Friday, you have the coast, or the almond blossom in the hills, to yourselves for a long walk. On Saturday evening, a shuttle takes you inland to Querença.

You sit down for dinner. Someone picks up a guitar. And for a moment, this is all you hear.

[Stop for six seconds. Let the music carry the scene.]

On Sunday, you come back to the square for the Festa das Chouriças. You try the grilled sausage, browse the local crafts and spend the afternoon in the village. On Monday, you fly home.

[The music fades automatically from 1:12 to 1:24 on this slide. After "you fly home", let the last notes disappear. Take one quiet breath, then return to your normal speaking voice. Point to Gastronomy: the grilled chouriça in Querença and the orange festival in Portimão.]

Why might that invitation work? In January, the average daily high in Faro is about sixteen degrees, compared with seven across the UK. The weather might get people interested. The festival gives them a date to put in the diary.

Querença advertised this programme in 2026. We'd confirm the next dates before selling the trip.

[Turn to Presenter 3 in silence.]

Suppose our couple books today. How certain can we be that they'll arrive?

References and background
Programme: https://www.algarvemarafado.com/2026/01/19/festas-das-chouricas-em-querenca/
Almond blossom: https://www.portugalresident.com/ (Festival das Amendoeiras em Flor, Alta Mora, Castro Marim, February).
Climate normals: Faro station and UK national mean, 1991-2020. https://www.ipma.pt/bin/file.data/climate-normal/cn_91-20_FARO.pdf and https://www.metoffice.gov.uk/research/climate/maps-and-data/location-specific-long-term-averages/gcwuvhmch%26lang%3Den
Carnival and orange festival: confirm dates before presenting. Photo credits: add once the pictures are in. Dishes: Visit Portugal (Algarve gastronomy) and Barceló Algarve guide; confirm the winter menus with the resort kitchen.
Music: original synthesized Fado-inspired instrumental (plays on slide entry).

## Slide 5

5 · Why UK guests are a safe bet | 4:10–5:05 | Presenter 3

[Advance to silence. Point to the UK bar.]

To answer that, we compared cancellation rates across the ten countries that send us the most guests, using every booking in 2016, including the ones that fell through.

UK guests cancelled or didn't show up for about 9 percent of their bookings. The average of the ten countries is 15 percent. Only Germany and the Netherlands are lower than the UK, and by less than half a point.

So British guests are very reliable, and the UK is also our second-biggest market of the ten, with more than three thousand bookings in 2016. The caveat: this is one resort in one year, and most UK cancellations come through online travel agents.

[Pause.]

They turn up. But on the few occasions when they cancel, when do they do it?

References and background
Group 3, Delivery 1 refined hotel_bookings_clean.csv. Resort Hotel. Antonio, de Almeida and Nunes (2019), Hotel booking demand datasets. https://doi.org/10.1016/j.dib.2018.11.126
Charts: Vega-Altair, code in the 'code' folder (variants5.py).
Top 10 countries as in the Delivery 1 dashboard (guests of stays, both hotels, 2015-2017): Portugal, UK, France, Spain, Germany, Ireland, Italy, Belgium, Netherlands, United States. All Resort Hotel bookings (cancelled or not) with arrival in 2016: 16,419 bookings in those ten countries. Cancelled = is_canceled 1, which includes no-shows. Rates: Portugal 43.5% (8,289 bookings), Spain 19.9%, Italy 14.9%, United States 13.5%, Ireland 13.2%, France 10.1%, Belgium 9.2%, UK 8.9% (3,177), Germany 8.8%, Netherlands 8.4%. Average = unweighted mean of the ten rates = 15.0% (median 11.6%). The chart shows the average, the UK, and the two lowest countries; the highest is Portugal at 43.5%. The Jan-Feb 2016-17 version gives UK 10.8% against an average of 13.3%.


## Slide 6

6 · When guests cancelled | 5:05–6:00 | Presenter 3

[Follow the bars from top to bottom.]

In 2016 we had 284 UK cancellations. Five of them were guests who never showed up, and we count those with the last-minute group.

Most of them, 69 percent, happened more than a month before arrival. Another 26 percent happened between eight and thirty days out. Just 5 percent, fourteen cancellations, came in the final week, including arrival day and the five no-shows.

A seven-day fee would have applied to only those fourteen. We don't know whether the resort actually resold the rooms.

Because 95 percent of cancellations arrive at least a week ahead, there is usually time to resell the room, so we see no need for an extra fee.

How will we know if the campaign worked?

References and background
Group 3, Delivery 1 refined hotel_bookings_clean.csv. Resort Hotel. Antonio, de Almeida and Nunes (2019), Hotel booking demand datasets. https://doi.org/10.1016/j.dib.2018.11.126
Charts: Vega-Altair, code in the 'code' folder (timing2016.py).
UK, arrivals in 2016 (3,177 bookings, 284 cancelled, of which 5 no-shows). Days before arrival = arrival_date minus reservation_status_date; no-shows are counted in 0 to 7 days. 196 over 30 days (69.0%), 74 from 8 to 30 days (26.1%), 14 from 0 to 7 days (4.9%); 284 in total. Without the no-shows: 70.3%, 26.5%, 3.2% of 279. The official status date is a proxy for cancellation timing. These data cannot identify a fee threshold or its effect.


## Slide 7



Conclusions panel: the UK market grew in 2017 (bookings +92%, guest nights +87%, January and February); it overtook Portugal in guest nights (4,052 against 3,344, from 411 against 1,066 bookings; in 2016 it was 2,162 against 2,970); each UK booking brings about ten guest nights (9.9) against three for Portugal (3.1). 'Valuable' here means guest nights; revenue per guest night is lower for the UK, so do not claim more revenue.

## Slide 8

7 · Conclusions and decision | 6:00–7:00 | Presenter 3

[Look at the decision makers.]

Three conclusions. First, January and February are our quietest months: in January we sell about a quarter of what we sell in August. Second, UK guests fit those months: far fewer bookings than Portugal, but almost as many guest nights, with a four-night median stay, and they cancel far less than most countries: 9 percent of bookings in 2016, against 15 percent on average for our top ten. Third, cancellations come early: 95 percent of UK cancellations arrive over a week before the stay, so a last-week fee would reach very few.

So today we're asking for approval to prepare one festival weekend.

First, check recent UK demand, available rooms, festival dates and transport costs.

Then randomly split potential UK customers into two groups. One sees our festival offer. The other sees our usual marketing for the same dates. Both get the same booking conditions and reminders.

After checkout, compare guest nights per thousand people in each group, including those who never booked. Did we bring in extra stays? Did we earn more after paying for advertising and transport?

[Slow down. Return to the couple from slide 4.]

Our couple in Manchester is worth eight guest nights only if they turn up.

We can't change the seasons. But we can change the reasons people visit us.

[Pause.]

Thank you. What questions do you have?

References and background
Proposed test by Group 3, in three steps: 01 Check availability (UK demand, rooms, festival dates, transport costs). 02 Test the offer (random split between the festival offer and usual marketing for the same dates). 03 Measure the results (guest nights per 1,000 people in each group, minus campaign and transfer costs). Allow three minutes for questions after the seven-minute talk. Check for displacement of other bookings. No campaign outcome is assumed.
95% = (196 + 74) / 284 UK cancellations in 2016, no-shows counted in the last week.

## Slide 9

Leave this slide up during the three minutes of questions.

The photos are in the same order as the names. Check that each name sits under the right person.

