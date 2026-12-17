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

## 4. Rhythm and narrative

**The story arc.** The talk follows one line: the problem, the opportunity, the experience, the proof that the opportunity is safe, the evidence that it is growing, and the big idea. Each step answers the question the audience would ask next. If January and February are quiet, which market can fill them? Why would those guests come? Can we trust them not to cancel? Are they still growing?

**Opening.** The talk starts with a question to the audience instead of a chart: when you picture the Algarve, what month comes to mind? Most people think of July or August, and that is the point of slide 2, where January turns out to be about a quarter of August.

**Pace of the talk.** We planned seven minutes, shared by three speakers, with one clear message per slide and a title that states it.

- **Speaker 1, slides 1 to 3: the problem and the opportunity.** The first speaker moves quickly: one chart per message, with a pause so the audience can compare the bars.
- **Speaker 2, slides 4 to 6: the experience and the proof.** Slide 4 is the slowest moment, and we gave it about two minutes. It has no chart. Music plays while the speaker tells the story of a winter weekend in Querença, and we stop speaking for a few seconds to let the music carry the scene before the weather comparison brings the audience back to data. Slides 5 and 6 then show that UK guests are reliable: the cancellation rate and the timing of cancellations.
- **Speaker 3, slides 7 to 9: the growth and the conclusions.** The third speaker presents the year-on-year growth of the UK market, finishes on the conclusions and the big idea, and closes with the team slide.

**Handovers.** The speaker changes where the story changes: after the opportunity (slide 3) and after the proof of reliability (slide 6). Each speaker therefore owns one part of the argument: the problem and the opportunity, the experience and the evidence that the UK is safe, and the evidence that it is growing.

**Closing.** The conclusions slide lists five short points and ends on the big idea. The team slide stays on the screen during the three minutes of questions.

## 5. Data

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

## 6. Design decisions

We followed the task's guidance on legibility, titles, legends and labels, and we kept the style of a Business template throughout.

**Charts built for the message.**

- **Slide 2.** The two quiet months are in red and the other months in grey, so the audience sees the problem before reading a number. August is labelled as the highest.
- **Slide 3.** The UK is in red and Portugal in blue, with absolute values and labels on the bars. We show bookings and guest nights side by side, because the story is the difference between the two. We changed this chart from percentages to absolute values so that the figures can be checked against the table above.
- **Slide 5.** We show four bars: the top-10 average, the UK, the second lowest country and the lowest. The UK is in red and the others in grey or sky blue. We removed Portugal and the highest country, because the point is how the UK compares with the typical country and with the best ones, not which country is worst.
- **Slide 6.** A donut with three colours: blue for more than 30 days, yellow for 8–30 days, red for 0–7 days. The red slice is the one that matters for the client (the room cannot be resold), and it is the smallest.
- **Slide 7.** The two charts use the same colours as the slides before: the UK is always red, Portugal grey or blue, and 2016 and 2017 are sky blue and red with a shared legend.


**Slide 4 (experience).** It has no chart. It gives the audience a reason to believe in the winter offer. The almond blossom, the piano festival and the Loulé Carnival, the festivals of Querença and Portimão, and the weather comparison between Algarve and UK. Music plays when the slide appears while the presenter tells a short story of a winter weekend.

## 7. Decisions and limitations

**Decisions along the way.** These are the choices that changed the story, and the reasons.

1. **Slide 6 counts no-shows in the 0–7 days group.** The alternative, leaving them out, gives a slightly more favourable picture; we chose the stricter one. Counting no-shows, 95% of UK cancellations still arrive at least a week ahead.
2. **"More valuable" means more guest nights, not more revenue.** We base the claim on guest nights, and on the fact that one UK booking fills the resort for about ten nights against about three for Portugal.
3. **Slides 2 and 3 count guest nights.** The Delivery 1 dashboard counts guests (people), which is a different measure. Guest nights are the better measure of how full the resort is. The two are not interchangeable, so we label the unit on every chart.

**Limitations.** These are the limitations we found:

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

**Donato Fuejo (Storyteller Lead).** Narrative strategist and scriptwriter of the presentation.

- **Narrative architecture:** defines the thread of the presentation (context, statement of the problem, main findings and conclusions) and selects only the indicators that support the central thesis.
- **Structure of the talk:** writes the script of the talk with communicative rigour, designs the transitions between blocks, and writes the headline of each slide so that it directly summarises the conclusion of each chart.

**Oscar Romero (Data Wrangler).** Technical validation and consistency.

- **Data preparation and validation:** cleans, structures and checks the datasets so that the aggregations and statistical calculations behind the visualisations are accurate and reproducible.
- **Methodological validity:** makes sure that the visual summary does not compromise the accuracy of the results, and prepares complementary data to answer technical questions during the question time.

**Guillem Calvo (QA and Viz Director).** Visualisation designer and coordinator of the staging.

- **Visual design and legibility:** turns the data into clear and efficient charts, applying good practices of visual perception (removing superfluous elements, colour hierarchy, adequate contrast and typography that is legible when projected in the room).
- **Live visual synchronisation:** structures the progressive presentation of information (layered reveal) so that the visual support follows the pace of the oral delivery without overloading the audience cognitively.

## 10. Feedback and refinement

We presented the project to two siblings of ours who have experience in the consulting world, Luis and Leyre.

**Luis: time scale and aggregation.**

- **Problem:** some UK behaviours were studied for January and February by adding up the values, and others by taking the average. Some charts also compared annual averages with winter averages.
- **Solution:**
  - We unified the aggregation metric.
  - We separated the two cases: one study of the trend in cancellations, and one winter study for everything else, which is the majority of the analysis.

**Leyre: colour and percentages.**

- **Problem 1, no colour pattern:** the charts did not follow a consistent colour scheme. She suggested creating a company brand.
- **Problem 2, confusing percentages:** some charts showed percentages in a confusing way. In some the categories add up to 100%, and in others there is no reason for them to.
- **Solution:**
  - Charts whose categories add up to 100% are shown as pie charts. The others use the format that suits each case best.
  - We unified the colours into three main brand tones and one neutral grey.

**Feedback from Delivery 1.**

- We tried to apply the conclusions of the Delivery 1 tutorial: keep the visual output as clear and clean as possible, and make sure every element adds something. We also made sure the sources are cited.

## 11. Tools

- **Python** (pandas for data preparation, vega-altair for the charts) for the analysis and the figures.
- **PowerPoint** for the slide deck, with a template.
- **TODO (group):** add any other tool you used (for example for the photos, the audio or the team slide).

## 12. Sources and reused material

- **Dataset.** Antonio, N., de Almeida, A. and Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief*, 22, 41–49. <https://doi.org/10.1016/j.dib.2018.11.126>
- **Climate figures.** IPMA, Faro station, climate normals 1991–2020, and the Met Office UK long-term averages 1991–2020.
- **Events.** 2026 programme of Algarve Marafado (Festa das Chouriças, Querença); Algarve International Piano Festival, Loulé Carnival and Festa da Laranja (Visit Algarve and local press); almond blossom festival (Portugal Resident); dishes from Visit Portugal and the Barceló guide.
- **Team photos.** Our own photographs on coloured backgrounds.
- **Code.** Written for this task with the libraries named above (pandas and vega-altair).

