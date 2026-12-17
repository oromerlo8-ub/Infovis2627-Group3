# Task 2: Storytelling. Winter campaign in the Algarve

**Group 3 · Check-In / Check-Up S.L.** (our fictional consultancy)  
Guillem Calvo, Oscar Romero and Donato Fuejo  
Presentation and Visualization 2026–27 · Prof. Mireia Ribera · Universitat de Barcelona (MSc Fundamental Principles of Data Science)

> **Big idea.** Let's make January and February your new busy season!

---

## 1. Summary

We reuse the hotel-bookings dataset of Delivery 1 and play the role of a small consultancy, Check-In / Check-Up S.L. ("We check up your data, you check in the guests"). Our client is the Resort Hotel in the Algarve. Its winter months are quiet, and we argue that British guests are the best market to fill them: they stay longer than Portuguese guests, they cancel less than most countries, their cancellations come early enough to resell the room, and their demand grew in 2017 until the UK overtook Portugal in guest nights.

The presentation has nine slides, six charts built with vega-altair, on slides 2, 3, 5, 6 and 7. This report explains who the story is for, how it is built, why each chart looks the way it does, and where every number comes from.

## 2. Message, audience and goals

**Message (big idea).** *Let's make January and February your new busy season!* It is the last line of the presentation and is supported by five findings: January and February are the quietest months, UK guests stay longer, UK guests are reliable, their cancellations come early, and UK demand is growing.

**Main audience.** The resort's decision makers (management, marketing and revenue). We chose them because a message about which market to target is a decision for them.

**Their goal.** Fill rooms in the quiet months without taking on the risk of cancellations.

**Our goal as presenters.** Persuade them that the UK is the market to target for the winter months, and that the data supports it.

## 3. The story, slide by slide

The narrative moves from the problem, to the opportunity, to the proof that the opportunity is safe, to the evidence that it is growing, and ends with the big idea. Each slide title states its message in a sentence.

| # | Slide | Message | Chart |
|---|---|---|---|
| 1 | Title | We are a consultancy and the topic is the winter campaign in the Algarve. | none |
| 2 | January and February were the quietest months | The problem: January arrivals were about a quarter of August. | Columns of guest nights by arrival month, 2016 |
| 3 | Fewer UK bookings brought more nights | The opportunity: the UK has far fewer bookings than Portugal but nearly as many guest nights. | Two bar charts: completed bookings and guest nights, UK and Portugal, January and February 2016 |
| 4 | Key highlights in the região | The experience: culture, weather and gastronomy that give British guests a reason to come. | none (photos, weather figures, music) |
| 5 | Trustworthy customers | UK guests cancel less than the top-10 average. | Bars of the cancellation rate, 2016 |
| 6 | Only 5% of cancellations came within a week of arrival | When UK guests do cancel, there is time to resell the room. | Donut of UK cancellations by days before arrival, 2016 |
| 7 | Winter 2017: UK demand evolution | UK demand grew in 2017 and the UK overtook Portugal in guest nights. | Two charts: year-on-year bookings and guest nights, and UK against Portugal in 2017 |
| 8 | Conclusions | Five bullet points and the big idea. | none |
| 9 | The team | Who we are, with the consultancy slogan. | none |


## 4. Data

**Dataset.** The same one as in Delivery 1, in the cleaned version of our Delivery 1 resubmission. We use the Resort Hotel only, because the story is about an Algarve resort. Arrivals run from July 2015 to August 2017, so 2016 is the only complete calendar year, and January and February exist only for 2016 and 2017.

**Definitions used in every chart.**

- **Completed booking:** a booking that was not cancelled (`is_canceled = 0`).
- **Guest nights:** guests (adults, children and babies) multiplied by the nights of the stay (weekend and week nights), summed over completed bookings and assigned to the arrival month.
- **Cancelled:** `is_canceled = 1`, which includes no-shows.
- **Days before arrival (slide 6):** the arrival date minus the date of the cancellation (`reservation_status_date`). No-shows are counted in the 0–7 days group.
- **Top-10 countries (slide 5):** the ten countries that sent the most guests in Delivery 1 (Portugal, UK, France, Spain, Germany, Ireland, Italy, Belgium, Netherlands, USA). We kept the list from the Delivery 1 dashboard so that the two deliverables agree.

**Figures behind the slides.**

| Slide | Figures |
|---|---|
| 2 | Guest nights in 2016: January 3,449, February 5,976, August 13,136 (the highest). January is 26% of August. |
| 3 | January and February 2016, completed bookings and guest nights. UK: 214 bookings, 2,162 guest nights, median stay four nights. Portugal: 963 bookings, 2,970 guest nights, median stay one night. |
| 5 | Share of bookings cancelled in 2016: UK 8.9%, top-10 average 15.0%, Germany 8.8% (second lowest), Netherlands 8.4% (lowest). |
| 6 | UK cancellations for stays due in 2016: 284. Over 30 days before arrival 69%, 8–30 days 26%, 0–7 days 5% (no-shows included). |
| 7 | January and February, UK. Completed bookings 214 in 2016 and 411 in 2017 (+92%). Guest nights 2,162 and 4,052 (+87%). In 2017 Portugal had 1,066 bookings and 3,344 guest nights, so the UK had 61% fewer bookings and 21% more guest nights. |

## 5. Design decisions

We followed the task's guidance on legibility, titles, legends and labels, and we kept the style of a Business template throughout.

**Charts built for the message.**

- **Slide 2.** The two quiet months are in red and the other months in grey, so the audience sees the problem before reading a number. August is labelled as the highest.
- **Slide 3.** The UK is in red and Portugal in blue, with absolute values and labels on the bars. We show bookings and guest nights side by side, because the story is the difference between the two. We changed this chart from percentages to absolute values so that the figures can be checked against the table above.
- **Slide 5.** We show four bars: the top-10 average, the UK, the second lowest country and the lowest. The UK is in red and the others in grey or sky blue. We removed Portugal and the highest country, because the point is how the UK compares with the typical country and with the best ones, not which country is worst.
- **Slide 6.** A donut with three colours: blue for more than 30 days, yellow for 8–30 days, red for 0–7 days. The red slice is the one that matters for the client (the room cannot be resold), and it is the smallest.
- **Slide 7.** The two charts use the same colours as the slides before: the UK is always red, Portugal grey or blue, and 2016 and 2017 are sky blue and red with a shared legend.


**Slide 4 (experience).** It has no chart. It gives the audience a reason to believe in the winter offer. The almond blossom, the piano festival and the Loulé Carnival, the festivals of Querença and Portimão, and the weather comparison between Algarve and UK. Music plays when the slide appears while the presenter tells a short story of a winter weekend.

## 6. Decisions along the way

These are the choices that changed the story, and the reasons.

1. **The 2017 cancellation rate is higher, and it is not on the slides.** In January and February 2017 the UK cancellation rate rose to 15.4%, but it is still below the top-10 average for the same period (18.1%). The claim that UK guests are reliable therefore holds in both years, but the 2017 figures are only in this report and in `code/data/yoy_b_cancellation_rate.csv`.
2. **Slide 6 counts no-shows in the 0–7 days group.** The alternative, leaving them out, gives a slightly more favourable picture; we chose the stricter one. Counting no-shows, 95% of UK cancellations still arrive at least a week ahead.
3. **We compare averages, not medians, on slide 5, and each country's own proportion.** Each country's rate is its cancelled bookings divided by its own bookings. We did not weight countries by their number of reservations.
4. **"More valuable" means more guest nights, not more revenue.** We base the claim on guest nights, and on the fact that one UK booking fills the resort for about ten nights against about three for Portugal.
5. **Slides 2 and 3 count guest nights.** The Delivery 1 dashboard counts guests (people), which is a different measure. Guest nights are the better measure of how full the resort is. The two are not interchangeable, so we label the unit on every chart.

## 7. Limitations

- The data covers one resort and two winters (January and February of 2016 and 2017), and 2016 is the only complete year. UK figures for January and February come from a few hundred bookings each year, so the percentages move quite a lot.
- The 2017 data stops in August 2017, so it cannot say whether the growth in the UK market continued.
- Guest nights are not revenue or profit, and the data does not say how many of the cancelled rooms were resold. "Valuable" in our conclusions means guest nights.
- We keep repeated rows, as in Delivery 1, because the dataset has no unique booking identifier.

## 8. Files in the delivery

All of them are in `Delivery 2\Final`.

- **Presentation:** `Delivery 2 presentation.pptx`. It includes the images and the audio, and works offline.
- **Code:** `code/` contains one Python script per group of charts, all written with vega-altair and pandas.
  - `make_charts.py`: shared colours and styling, and the slide 2 and slide 3 charts.
  - `variants5.py`: the slide 5 chart and the variants we compared.
  - `timing2016.py` and `timing2016_donut.py`: the slide 6 timing analysis and donut.
  - `yoy.py`: the year-on-year charts of slide 7.
  - `uk_vs_portugal_2017.py`: the UK against Portugal chart of slide 7.
  - `timing2017_compare.py`: a comparison of cancellation timing, UK against Portugal in 2017, that is not in the final deck.
- **Processed data:** `code/data/` has one CSV per chart, with the numbers shown on the slides.
- **Chart images:** `code/images/` has the PNG of each chart as used in the deck.

Chart code reads the cleaned Delivery 1 dataset, Resort Hotel only, and writes the images and the CSVs. Charts are saved at a scale factor of 3 to keep them sharp when projected.

## 9. Duties of each member

We worked together, we made two brainstorming sessions and eventually did the presentation step by step, each one raising their opinions when we didn't agree. And we adapted the project to a final version where we all agreed.

## 10. Tools

- **Python** (pandas for data preparation, vega-altair for the charts) for the analysis and the figures.
- **PowerPoint** for the slide deck, with a template.
- **TODO (group):** add any other tool you used (for example for the photos, the audio or the team slide).

## 11. Sources and reused material

- **Dataset.** Antonio, N., de Almeida, A. and Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief*, 22, 41–49. <https://doi.org/10.1016/j.dib.2018.11.126>
- **Climate figures.** IPMA, Faro station, climate normals 1991–2020, and the Met Office UK long-term averages 1991–2020.
- **Events.** 2026 programme of Algarve Marafado (Festa das Chouriças, Querença); Algarve International Piano Festival, Loulé Carnival and Festa da Laranja (Visit Algarve and local press); almond blossom festival (Portugal Resident); dishes from Visit Portugal and the Barceló guide.
- **Team photos.** Our own photographs on coloured backgrounds.
- **Code.** Written for this task with the libraries named above (pandas and vega-altair).

