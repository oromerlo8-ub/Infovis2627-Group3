```{=latex}
\begin{titlepage}
\centering
\vspace*{1.5cm}
{\large Universitat de Barcelona\par}
\vspace{0.3cm}
{\large Master in Fundamental Principles of Data Science\par}
\vspace{2.2cm}
{\Large Presentation and Visualization\par}
\vspace{0.6cm}
{\huge\bfseries Delivery 1: Dashboard\par}
\vspace{0.4cm}
{\Large Hotel guests in Lisbon and the Algarve\par}
\vspace{0.4cm}
{\large Resubmission\par}
\vspace{2.2cm}
{\large Group 3\par}
\vspace{0.3cm}
{\large Guillem Calvo\par Oscar Romero\par Donato Fuejo\par}
\vspace{2cm}
{\large Teacher: Mireia Ribera\par}
\vspace{0.3cm}
{\large Academic year 2026--2027\par}
\vspace{0.3cm}
{\large December 2026\par}
\vfill
{\small Data: Antonio, de Almeida and Nunes (2019), Hotel booking demand datasets, \emph{Data in Brief} 22, 41--49.\par}
\end{titlepage}
\setcounter{tocdepth}{1}
\tableofcontents
\newpage
```


# Part 1. Exploratory Data Analysis


## Dataset scope and coverage

We compared 119,390 bookings at a Lisbon city hotel and an Algarve resort to see how demand changed through the year. Arrivals ran from July 2015 to August 2017, making 2016 the only complete year. We therefore compared the hotels month by month, since annual totals would give 2016 an advantage simply because it covers more months. We grouped the 32 fields (15 categorical and 17 numerical) by what they tell us about the guests, their stay and the booking itself (Figures 1.1–1.4).

## Data cleaning criteria

When we added up the adults, children and babies on each booking, we found 180 with nobody listed, so we excluded them. We also removed a negative nightly rate (−6.38), a rate of 5,400 above our 5,000 cutoff, and two bookings listing nine or more babies, which we judged to be recording errors. Five more had a missing child count or an undefined market segment or booking channel. Removing these 189 rows left 119,201 bookings (Figure 1.5).

A missing entry meant different things depending on the field. We recorded “No agent” or “No company” when no intermediary was listed and treated 1,169 undefined meal entries as “No meal package”. For 478 bookings we had no way to establish the guest’s country, so we used “Unknown”. We interpreted CN as Canada in 1,279 bookings because China already appeared as CHN and Canada was otherwise absent, although the records cannot confirm that assumption.

We kept unusual entries that could represent real bookings, including zero prices, zero nights, children booked without adults, large groups and 27 check-out date discrepancies. Of the original rows, 31,994 repeated an earlier row exactly. Without a booking identifier, we could have erased separate reservations by removing every match, so we kept the 31,980 repeats that remained after cleaning.

## Booking patterns and analytical decisions

Looking at how far ahead people booked, we saw that a few very early reservations pulled the mean up to 104 days. We chose the median of 69 days because it better describes a typical booking (Figure 1.6). Most stays lasted one to four nights, with peaks at one and two weeks, and Portugal accounted for 40.7% of bookings (Figures 1.7–1.8). Prices varied most at the resort, where the median nightly rate rose from 46.8 in November to 180.4 in August (Figures 1.9–1.10).

In the raw data, 37.0% of bookings were cancelled, but the rate ranged from 9.6% for bookings made within a week of arrival to 67.7% for those made more than a year ahead. For non-refundable bookings it reached 99.4%, a figure repeated entries may have inflated (Figure 1.11). We therefore kept booking lead time alongside cancellations, and calculated the arrival date, total guests and total nights for each booking so we could compare demand by hotel, country and price. We left final reservation status out of any prediction because it already tells us whether the booking was cancelled. These findings describe a historical period. For current planning, we would need fresh bookings daily or monthly, depending on the decision.

## Figures

![Table listing, for fields 1 to 16, their meaning, data type, order and whether they are temporal or geographic.](<Part 1 - Exploratory Data Analysis/images/dictionary_A1_meaning_type.png>)

*Figure 1.1. What fields 1–16 measure and how we classified them.*

![Second part of the meaning and data type table, fields 17 to 32.](<Part 1 - Exploratory Data Analysis/images/dictionary_A2_meaning_type.png>)

*Figure 1.2. What fields 17–32 measure and how we classified them.*

![Table of range or domain, units, precision needed and missing placeholders for fields 1 to 16.](<Part 1 - Exploratory Data Analysis/images/dictionary_B1_values.png>)

*Figure 1.3. Values, units, precision and missing entries for fields 1–16.*

![Table of range or domain, units, precision needed and missing placeholders for fields 17 to 32.](<Part 1 - Exploratory Data Analysis/images/dictionary_B2_values.png>)

*Figure 1.4. Values, units, precision and missing entries for fields 17–32.*

![Bar chart of bookings affected by each quality issue; company NULL affects 94.3 percent and duplicates 26.8 percent.](<Part 1 - Exploratory Data Analysis/images/quality_issues.png>)

*Figure 1.5. Bookings affected by each data quality issue.*

![Histogram of lead time: bookings spread from the same day to about a year ahead, with a median of 69 days and a long tail to 737 days.](<Part 1 - Exploratory Data Analysis/images/eda_lead_time.png>)

*Figure 1.6. Days between booking and arrival. Early bookings pull the mean above the median.*

![Bar chart of nights per booking: most stays last 1 to 4 nights, with peaks at 7 and 14.](<Part 1 - Exploratory Data Analysis/images/eda_total_nights.png>)

*Figure 1.7. Nights per booking. Most stays last one to four nights, with smaller peaks at seven and fourteen.*

![Bar chart of the ten main countries: Portugal 40.7 percent, then United Kingdom, France and Spain.](<Part 1 - Exploratory Data Analysis/images/eda_countries.png>)

*Figure 1.8. The ten most frequent countries of origin in the booking records.*

![Line chart of monthly bookings by hotel: the city hotel is always higher, both follow a yearly cycle.](<Part 1 - Exploratory Data Analysis/images/eda_bookings_over_time.png>)

*Figure 1.9. Monthly bookings at the city hotel and the resort.*

![Line chart of median price by month: the resort peaks in August at 180.4, the city hotel stays between 79 and 119.](<Part 1 - Exploratory Data Analysis/images/eda_price_by_month.png>)

*Figure 1.10. Median nightly rate by month at each hotel.*

![Four bar charts of cancellation rates by lead time, deposit type, market segment and country.](<Part 1 - Exploratory Data Analysis/images/eda_cancellation_rates.png>)

*Figure 1.11. Cancellation rates by booking lead time, deposit, market segment and country.*

## Data source

Antonio, N., de Almeida, A. and Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief*, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126

*Use of AI in this part: Claude analysed the data, wrote the code of the exploration notebooks and of the cleaning script and drafted a first text considering the cleaning decisions and a selection of simple graphs that could be used; we chose the cleaning rules, checked the figures against the notebook outputs, rewrote and completed the text.*

```{=latex}
\newpage
```


# Part 2. Audience


## Target audience and reporting context

We designed the dashboard for the analysts of a regional tourism observatory, a team of about four people who prepare a monthly report on Lisbon and the Algarve for the regional tourism board, their internal customer. They read charts of different complexities every week, from simple line and bar charts to graphs that combine several variables. They will use it on an office desktop computer with a 16:9 screen, the only platform we design for, once a month when they write the report and occasionally when the board asks for a campaign. The data has no personal information, only aggregated bookings, so it can be shared inside the observatory without restrictions. Our bookings come from one city hotel in Lisbon and one resort in the Algarve: this gives the analysts two destinations to compare, but they would need records from more hotels before drawing conclusions about either region.

## Persona and scenario

Natalia (Figure 2.1) is a tourism analyst who advises the board on when and where to promote Lisbon and the Algarve. Her goal is to decide which markets the next campaign should reach and when it should start. What keeps her up at night is presenting a recommendation that turns out to be wrong because a partial year or a cancelled booking distorted a figure.

Scenario: in the first days of each month, Natalia sits at her desk to prepare the report. She opens the dashboard, reads the four key figures and follows the two hotels through the seasons to see where their busiest months coincide and where they differ. Because she has deuteranopia, the labels and different line styles help her keep track of each hotel. She then opens the detail screen to see which markets fill each hotel, how long they stay and how early they book. The scenario ends when she has written whom the next campaign should reach and when it should begin.

| Persona card | Natalia, 47, tourism analyst |
|---|---|
| Characteristics | Degree in economics; ten years at the observatory; methodical; deuteranopia (red-green colour vision deficiency) |
| Context | Monthly report for the tourism board; works alone at her desk and presents the conclusions to her team |
| Technology | Desktop computer with a 24-inch 16:9 screen and a mouse; uses spreadsheets and reads charts of different complexities every week |
| Goals | Know when each destination is busiest, which markets fill it and how far ahead they book |
| Desires | One screen per topic, exact values when she needs them, the same filters on both screens |
| Pains | Country codes she has to translate, partial years mixed with complete ones, red-green colour codes, charts without units |

*Figure 2.1. Persona card of Natalia, following the course's persona technique (characteristics, technology, goals, desires and pains).*

## Analytical questions by dashboard screen

| # | Question | Screen |
|---|---|---|
| Q1 | When does each hotel receive the most guests? | Main |
| Q2 | Where do guests come from, and how does the mix differ between hotels? | Detail |
| Q3 | How long do guests from each market stay? | Detail |
| Q4 | What share of bookings is cancelled, and which months and markets see the greatest losses? | Main |
| Q5 | How far ahead do guests from each market book? | Detail |
| Q6 | How does the nightly rate change through the year at each hotel? | Main |

*Use of AI in this part: Claude created a simple structure draft and helped doing brainstorming when we got stuck; we chose the persona and the questions, Claude reviewed the text and made further suggestions.*

```{=latex}
\newpage
```


# Part 3. Reflection and Adjustment


## Field selection and scope of analysis

Part 1 explored the data bottom-up and Part 2 defined the audience and its questions top-down; this part is the "again" step, where we went back to the data with Natalia's six questions. For each question, we checked which fields could answer it and how far the evidence from two hotels would take us.

To see when each hotel was busiest, we needed arrival dates and guest numbers. To understand how a market travelled, we also needed the guests’ country, how long they stayed and how far ahead they booked. Together with nightly rates and cancellations, the records already covered those questions for both hotels. We could therefore leave market segment, customer type, deposit type and final reservation status out of the dashboard. A comparison across Lisbon and the Algarve as a whole would still need records from more hotels.

## Country labels and market grouping

Reading the first country labels meant working out that PRT stood for Portugal and GBR for the United Kingdom before we could even compare the two markets. We switched to full country names so the comparison was clear on the chart itself. Across the 178 entries, we recorded each abbreviation, its display name and the source of that name. We included the older entry for East Timor and kept “Unknown” for bookings with no country recorded. That gave all 119,201 cleaned bookings a label, while “Other” let us group the smaller markets in the chart of guest origins.

We interpreted CN as Canada because China already appeared as CHN and no other entry represented Canada. Under that assumption, Canada accounted for 1.1% of bookings and ranked 13th, leaving the ten largest markets unchanged.

## Non-refundable bookings and Portugal’s cancellation rate

Portugal stood out because 56.7% of its bookings were cancelled, compared with 37.1% overall. When we looked more closely, we found that many Portuguese bookings with non-refundable deposits had identical details. Leaving out the non-refundable bookings lowered Portugal’s rate to 39.0%, which showed how much this group influenced the comparison. Without a booking identifier, we could not tell which repeats were separate reservations, so we kept them and added a note beside the cancellation figures.

*Use of AI in this part: Claude wrote the notebook code that checks the country codes and drafted the text considering our decisions; we decided the country labels and how to treat the repeated bookings, reviewed and edited the text.*

```{=latex}
\newpage
```


# Part 4. Selection of Charts and Encoding


## Charts for each question

We chose each chart by the function of its question in the Visual Vocabulary and preferred charts Natalia already knows, adding a less usual one only where it shows something a common chart cannot.

| Question | Function | Chart | What we show |
|---|---|---|---|
| Q1. Busiest months | Evolution over time | Line chart | Monthly guests of each hotel, July 2015 to August 2017 |
| Q4. Cancellations | Evolution over time | Calendar heatmap | % of bookings cancelled, one row per hotel and year |
| Q6. Nightly rate | Evolution over time | Line chart | Median price per night of each hotel |
| Q2. Guest origins | Ranking, spatial | Dumbbell and map | Each country's share of guests at each hotel, and where they are |
| Q3. Length of stay | Distribution | Box plots | Median and spread of nights per stay |
| Q5. Booking lead time | Distribution | Box plots | Median and spread of days booked ahead |

## Encoding, preattentive attributes and Gestalt

Every main value is read by position or length, the most accurate channels of the course: the height of the lines in C1 and C3, the place of each dot in the dumbbell, and the boxes along a common axis. Colour hue is a preattentive attribute, so we use it for categories only: blue for the City Hotel and vermilion for the Resort Hotel (Okabe–Ito), and bluish green for the selected country. Because Natalia has deuteranopia and the two hotel colours have almost the same lightness, each hotel also has its own line style, point shape and direct label (redundant coding). The line charts label each line at its end instead of using a legend, so there is no going back and forth to a key. The selected country pops out through several attributes at once: green, a thicker outline, a bold name, a band behind its row and stripes in the boxes, so colour is never the only cue. No chart uses size, and nothing is animated.

Order also encodes: months follow the calendar, and countries are sorted by guests (or A to Z) with Other last, in the same order in the dumbbell and both box plots, so each country keeps its row.

Gestalt laws organise the screens. By proximity, the cancellation heatmap and the price chart sit under the guests chart and share its months, and the box plots share the country order of the dumbbell. By similarity, both hotels keep the same colour and style in every chart and on both screens. Connectedness joins the months of a line and the two dots of a country in the dumbbell; enclosure groups each chart in its card and marks the linked month with an outline. The guests chart is the focal point of the main screen, with 46% of its area.

## Colour in the heatmap

Colour is the weakest channel for a quantity, so in the heatmap it follows the course's rule: lightness of a single hue, darker meaning more. We use five ColorBrewer Purples classes (below 20% to 50% or more), clearly different in lightness, kept identical in the night theme so that "darker" never changes meaning. We write nothing in the cells: the heatmap is read by lightness alone, to show the pattern of the cancellations at a glance, and the exact value is in the tooltip, the keyboard value box and the data table. Lightness is then the only visual cue of this chart, which WCAG 1.4.1 asks to avoid; we accept it because the chart is read as a pattern and every value is also available as text. This replaces the first version (seven very similar purples, reversed at night, with dots), which was hard to read.

## The map

The map uses the Equal Earth projection, which keeps country areas true. Guest numbers are very skewed, so its single blue hue has five classes, one per power of ten (1 to 9 up to 10,000 or more), darker meaning more; grey means no guests. It has its own card next to the dumbbell, in the place of the ridgeline we had for the question of when each market travels: we preferred to see the ranking and the geography of the markets together, so we dropped that chart and the question it answered.

## Prototype and how it answers the questions

Both screens share one frame (Figures 4.1 and 4.2): title, four key figures, a filter panel and a footer with the source. On the main screen Natalia reads Q1 in the large line chart and relates it to Q4 and Q6 in the two charts below, which share its months. On the detail screen the dumbbell ranks the markets and the map next to it shows where they are (Q2), and the box plots answer Q3 and Q5. The main screen shows three charts; the detail screen shows four in three cards, as the two box plots share one card and one country axis, so each screen has at most three boxes to scan. We checked both themes with simulated deuteranopia (Figure 4.3): the hotel and selection colours reach 3:1 against their background, and all charts pass the DRACO design checks that apply to them.

## Figures

![Wireframe of the main screen: header, four KPI boxes, a large line chart, a calendar heatmap in five grey classes and a smaller line chart, and a filter panel on the right.](<Part 4 - Chart Selection and Encoding/images/lowfi_main_screen.png>)

*Figure 4.1. Our main screen layout at 1536 × 864 pixels.*

![Wireframe of the detail screen: header, four KPI boxes, a dumbbell chart, a world map in grey classes, two box plots side by side, and a filter panel with the selected country.](<Part 4 - Chart Selection and Encoding/images/lowfi_detail_screen.png>)

*Figure 4.2. Our layout for exploring guest origins and comparing markets.*

![Colour swatches of the dashboard with contrast ratios, in the light and night themes, with normal vision and with simulated deuteranopia, and the five heatmap classes.](<Part 4 - Chart Selection and Encoding/images/palette_check.png>)

*Figure 4.3. Hotel colours and heatmap classes in light and night mode, including simulated deuteranopia.*

*Use of AI in this part: Claude wrote the code of the encoding checks and the wireframes as well as writing the description of the dashboard prototype; we chose the charts, the colours and the layout, and reviewed and edited the text.*

```{=latex}
\newpage
```


# Part 5. Interaction Planning


## Principles

Interaction lets Natalia choose what to see, but every action has a cognitive cost: she must decide what to do and find her place again after the view changes (course 07). We therefore kept only interactions that serve one of her six questions, organised them with Shneiderman's mantra, "overview first, zoom and filter, then details on demand", and classified each one with the course's three types: manipulation of the data or encoding, exploration and navigation, and problem solving. Each interaction is described by its objective, trigger and action, and has a keyboard equivalent.

| # | Interaction | Course type | Mantra step |
|---|---|---|---|
| I1 | Hotel filter | Manipulation: what to show (filter) | Zoom and filter |
| I2 | Year filter | Manipulation: what to show (filter) | Zoom and filter |
| I3 | Filters kept between screens | Problem solving: linked views | Zoom and filter |
| I4 | Reset filters | Manipulation: what to show (filter) | Overview first |
| I5 | Linked month highlight | Problem solving: linked views | Details on demand |
| I6 | Tooltips | Problem solving: details on demand | Details on demand |
| I7 | Select a country | Problem solving: linked views | Details on demand |
| I8 | Sort toggle | Manipulation: how to show (order) | Outside the mantra |
| I9 | Table view | Manipulation: how to show (change style) | Details on demand |
| I10 | Night mode | Manipulation: how to show (change style) | Outside the mantra |

## Interactions between charts

The hotel and year filters (I1, I2) have the objective of comparing one destination or one season at a time; the trigger is a radio button or a list, and the action updates every key figure and chart of the screen. The link to the other screen carries them (I3), so Natalia does not have to remember and repeat her choice, and a reset button (I4) is always visible as a safe way back. The year labels name the partial years, "2015 (Jul–Dec)" and "2017 (Jan–Aug)", so they are not compared with 2016 by mistake.

On the main screen, the linked month (I5) relates guests, cancellations and price of the same month (Q1, Q4, Q6): pointing at a month, or reaching it with the arrow keys, marks it in the three charts with a rule or an outline and writes its values in the filter panel. On the detail screen, selecting a country (I7) follows one market through Q2, Q3 and Q5: a click on a dot, box or country of the map, on a country's name or anywhere on its row, the list, or Previous and Next highlight it in every chart and key figure, and a second click or "No country" clears it. Both screens open with no month or country selected, so the overview comes first.

## Interactions inside each chart

Tooltips (I6) give exact values with units without crowding the charts, also for a mark reached with the keyboard. The sort toggle (I8) orders the countries of the dumbbell and the box plots by guests, to see the ranking, or alphabetically, to find a known country quickly. Each chart has a Table button (I9) with its exact values, useful for screen readers and for copying numbers into the report, and the night mode (I10) adapts the colours to low vision and glare.

## Interactions we rejected

There is no animation: comparing frames of an animated chart relies on memory and suffers from change blindness, so the animated bubbles of our first version were removed. We also dropped the Chart / Map switch we had planned at first: the map now has its own card next to the dumbbell, so both views are seen together and no switch is needed. Zoom, pan and brushing were rejected because no chart shows more than 26 months or 12 countries, so everything already fits the screen, and drag or drill down would break the shared country order or need fields we left out in Part 3.

## Feasibility

Every chart feature was built in a small Vega-Altair test and compiled to SVG; the tables, reset and links need only HTML. Because each chart is embedded separately, with its own alternative text, selections are passed between charts with a few lines of JavaScript, built and tested in Part 6. Figures 5.1 and 5.2 show where each interaction appears.

## Figures

![Main screen wireframe with numbered marks: filters, reset, link, night mode, a dashed rule at the same month in both line charts and an outlined column in the heatmap, a tooltip and the Table buttons.](<Part 5 - Interaction Planning/images/prototype_main_interactions.png>)

*Figure 5.1. Main screen with interactions I1 to I6, I9 and I10. Source: our design; code: prototype_interactions.ipynb.*

![Detail screen wireframe with numbered marks: filters, reset, link, night mode, the selected country outlined in the dumbbell, the map and the box plots, a tooltip on the map, the sort toggle and the selected-country panel.](<Part 5 - Interaction Planning/images/prototype_detail_interactions.png>)

*Figure 5.2. Detail screen with interactions I1 to I4, I6, I7 and I8 to I10. Source: our design; code: prototype_interactions.ipynb.*

*Use of AI in this part: Claude proposed interaction options and wrote the feasibility tests and the annotated wireframes; we decided the interactions and made further polishing on the dashboard content.*

```{=latex}
\newpage
```


# Part 6. Implementation and Delivery


## How to open the dashboard

Open the folder `Part 6 - Implementation and Delivery/dashboard/` and double-click `index.html`, or open it in any web browser or in VS Code. No server, no command and no internet connection are needed: the data, the chart specifications and the Vega libraries are all local files in that folder. The dashboard is made for a computer screen in full-screen mode (F11): on a 16:9 screen of 1536 × 864 px or larger, each screen fits without scrolling. The link "Countries of the guests" leads to the detail screen, "Accessibility help" to `accessibility.html`, and "Night mode" switches to a dark theme.

## What was built

We built the two screens planned in Parts 4 and 5 for Natalia. The main screen (Figures 6.1 to 6.3) shows guests, cancellations and price per month: two line charts and a calendar heatmap that share the same months. The detail screen (Figures 6.4 and 6.5) shows where the guests come from (a dumbbell chart and, next to it, a world map) and how long each market stays and how early it books (two box plots). Both screens fit one 16:9 screen, use the Okabe–Ito colours, which stay distinct with Natalia's deuteranopia, and have a night mode.

After the teacher's feedback on our first delivery we changed two charts. The heatmap now uses five classes of one hue, darker meaning more, kept the same in the night mode, with no text in the cells; before, it had seven very similar purples, reversed at night, with dots. The animated bubble chart was removed, so the dashboard has no animation; it was first replaced by a static ridgeline, which we later removed to give the map its own card.

## Implementation decisions

`code/build_dashboard.ipynb` aggregates the cleaned bookings with pandas into six small tables in `data/processed/`, keeping the hotel, year, month and country so that every filter and selection still works; medians are computed in advance for each filter combination. The country charts count guests of stays, not bookings, because Natalia plans for people who travel.

The charts are built in a Jupyter notebook with Vega-Altair (`code/build_dashboard.ipynb`), one of the tools the assignment allows, and drawn as SVG. The pages are only plain HTML, CSS and JavaScript around them, because the keyboard navigation and announcements the accessibility guidelines require cannot be made with Altair alone. The data and the chart specifications are written as `data.js` and `specs.js`, so the pages open by double-click. The screens share `dashboard.css` and `dashboard.js`, and `theme.js` sets the night mode, which swaps each colour of the charts for a lighter or darker one, except the heatmap and map classes, so darker always means more.

All ten interactions of Part 5 were built: filters with reset, filters kept between screens, the linked month, tooltips, country selection, sorting, a Table button per chart and the night mode.

## Accessibility and review

Every chart can be used with the keyboard, has a text alternative and a data table, and, except in the heatmap and the map, never shows a value by colour alone: line styles and labels for the hotels, and the stripes, outline and bold name of the selected country. `code/build_dashboard.ipynb` checks every chart against the DRACO hard rules and compares every value Vega draws with pandas for all filter combinations; `code/browser_checks.ipynb` opens both screens in a browser, in both themes and at 200 % zoom, and runs 129 checks of interactions, keyboard use, text alternatives, contrast and layout, all passed; `code/final_review.ipynb` reviews the course checklists and takes the screenshots. Two limitations remain: the heatmap and the map show their values by lightness only, with the numbers in the tooltips and tables, and no chart of the detail screen reaches 40 % of its area. No real screen reader was used. In the data, 26.8 % of the rows repeat an earlier row and are kept, because without a booking identifier they cannot be told apart from separate reservations, so the key figures say "duplicates included".

## Use of AI

The code of the notebooks and of the dashboard pages was written with Claude, because we did not know enough HTML, CSS, JavaScript and Vega-Altair to build it alone. Every design option was proposed with alternatives and chosen by us, and each decision is recorded in our log. We read and tested the dashboard, re-ran the notebooks and compared the figures of the texts with their outputs. Claude also drafted this text, which we reviewed and edited.

## Figures

![Main screen: dark header band with the title, screen links and Night mode button, four key figures, a large line chart of guests per month for both hotels, a calendar heatmap of cancellations in five purple classes, a line chart of price, and the filter panel on the right.](<Part 6 - Implementation and Delivery/images/main_screen.png>)

*Figure 6.1. Main screen at first load, both hotels and all years, 1536 × 864 px. Source: dashboard/index.html; screenshot: final_review.ipynb.*

![Main screen used with the keyboard: a point of the guests chart has a blue-and-white focus ring, the other hotel's line is dimmed, a dark box shows the exact value, and October 2015 is marked in the three charts and written in the Selected month box.](<Part 6 - Implementation and Delivery/images/main_screen_keyboard.png>)

*Figure 6.2. Main screen used with the keyboard, with the focus ring, the value box and the linked month. Source: as Figure 6.1.*

![Main screen in night mode: dark page and chart boxes, the City Hotel line in sky blue and the Resort Hotel line in orange, the heatmap with the same five purple classes, and the filter panel.](<Part 6 - Implementation and Delivery/images/main_screen_night.png>)

*Figure 6.3. Main screen in night mode. Source: as Figure 6.1.*

![Detail screen at first load: four key figures, the dumbbell chart of the ten largest markets and Other, the world map of guests per country, the two box plots of nights and days booked ahead, and the filter panel with no country selected.](<Part 6 - Implementation and Delivery/images/detail_screen.png>)

*Figure 6.4. Detail screen at first load, with no country selected. Source: dashboard/detail.html; screenshot: final_review.ipynb.*

![Detail screen in night mode with United Kingdom selected: its row is highlighted in the dumbbell and the box plots with green striped boxes and a bold name, it is outlined in green on the map, and the panel shows its values.](<Part 6 - Implementation and Delivery/images/detail_screen_night.png>)

*Figure 6.5. Detail screen in night mode, United Kingdom selected. Source: as Figure 6.4.*

*Use of AI in this part: Claude made the code for the dashboard, and made a draft text that explained the files created. We followed Claude during the code implementations and made decisions on the go and at the end. More than 30 revisions were issued to Claude in order to arrive at the final version.*

```{=latex}
\newpage
```


# Part 7. Work Group and Reflections


## Work organisation

We tried to work together as much as possible, especially in brainstorming sessions, where we discussed the dataset, our persona's questions and the charts that could answer them. Each of us refined the texts individually, trying to keep them brief, because shorter texts are simpler to read and communicate our decisions more efficiently. We used AI, described in the last section, mainly to build the dashboard, since we did not have enough knowledge of HTML, CSS, JavaScript and Vega-Altair to build it on our own.

## Personal reflections

Using more "different" charts, beyond line charts and histograms, let us express ideas that are more complex. The calendar heatmap shows the cancellations of every month and year at once, the dumbbell chart compares how much each market weighs at the two hotels, and the map shows at a glance where the guests come from. Even though our dataset was somewhat limited, with only two hotels and a little over two years of bookings, we were able to create charts that we are satisfied with. As mentioned before, the use of AI allowed us to focus on creativity and on how to use the data, rather than spending our time learning how to build simple charts. In this way, most of our effort went into deciding what each chart should show and why, instead of into the code that draws it.

## Use of AI and how we reviewed it

The only AI tool we used was Claude, in these places: the code of every notebook and of the cleaning script (Parts 1 to 6), the code of the dashboard pages (Part 6), first drafts of the texts of Parts 1 to 6, the formatting of the PDF files, and checks of our work against the course's guidelines. Claude never decided alone: for every design choice it proposed two or three options with their reasons, and we chose one; each choice is recorded in our decision log. We reviewed its work in four ways: we read and edited the drafts of every text, we re-ran the notebooks and checked the figures quoted in the texts against their outputs, we opened and used the dashboard ourselves and asked for changes, and we went through the options it proposed before choosing.

The teacher's feedback on our first delivery showed us that this review was not enough: the persona was incomplete, the encoding decisions were not explained, the colours of the heatmap went against good practice and the animated bubble chart was not justified. For this resubmission we completed the persona, explained the encoding with preattentive attributes and Gestalt laws, changed the heatmap colours, removed the animation and justified every interaction with the course's models, and each part now states how AI was used in it.

```{=latex}
\newpage
```


# Acknowledgements and use of AI


## How the project was planned

Before any code was written, we set up a folder of planning documents, `Claude instructions`, that Claude had to follow throughout the project. It is not part of this delivery, but it can be shown on request.

- `spec.md`: the goal of the project, the dataset and its known problems, what was already decided (tools, two screens, accessibility as a requirement, desktop or tablet only), what we decide and the AI only proposes (audience, persona, questions, fields, cleaning rules, charts and interactions), and the quality criteria.
- `architecture.md`: the folder structure, the tools (pandas, Vega-Altair, plain HTML, CSS and JavaScript), which course material to read for each part, how the dashboard must open (by double-click, with no server), and how conflicts between the brief, the course and the skills are settled.
- `tasks.md`: the work split into phases, one per part of the brief, each task with a check that says when it is done; the tasks marked as our decisions could only be closed after we chose among the options.
- `aiRules.md`: the rules for the AI: plan before acting, never change data by hand, propose two or three options and wait for our choice, record every decision and every use of AI in a decision log, say so when unsure instead of guessing, and stop and ask when the documents disagree.
- `skills/`: five guides from the course repository that set how the notebooks, the charts and the pages must be written: data-viz best practices, the DRACO design rules, accessible Jupyter notebooks, pattern rules for colour and heatmaps, and WCAG 2.2 accessibility.

Every decision and every deviation from these documents was written in the decision log (`log.md`) with its date, the task, who decided and why.

## Data

- Hotel bookings: Antonio, N., de Almeida, A. and Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief*, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126 (file `Course information/hotel_bookings_dataset.csv`, provided by the course).
- World map: `data/external/world-110m.json`, TopoJSON from vega-datasets 3.2.1 (Natural Earth, 1:110 million).
- Country names: ISO 3166 names, checked in `Part 3 - Reflection and Adjustment/code/country_names.ipynb`.

## Software and reused code

- Python with pandas, matplotlib, Vega-Altair 6.2, vl-convert and Playwright (checks in a headless browser).
- Vega 6.2.0, Vega-Lite 6.4.1 and vega-embed 7.1.0, copied in `Part 6 - Implementation and Delivery/dashboard/lib/` with their BSD-3-Clause licences.
- Patterns reused as inspiration: the WAI-ARIA select-only combobox (country list), an SVG overlay for the keyboard focus ring, and the DRACO hard rules (draco-core v0.0.6, UW Interactive Data Lab, Dominik Moritz et al., 2019), checked by our own code.

## Use of AI

The only AI tool used was **Claude**. Where it was used, and what we did:

- Part 1: Claude analysed the data, wrote the code of the exploration notebooks and of the cleaning script, and drafted a first text with the cleaning decisions and a selection of simple charts. We chose the cleaning rules, checked the figures against the notebook outputs, and rewrote and completed the text.
- Part 2: Claude drafted a simple structure and helped us brainstorm when we got stuck. We chose the persona and the questions; Claude then reviewed our text and made further suggestions.
- Part 3: Claude wrote the code that checks the country codes and drafted the text from our decisions. We decided the country labels and how to treat the repeated bookings, and reviewed and edited the text.
- Part 4: Claude wrote the code of the encoding checks and of the wireframes, and the description of the dashboard prototype. We chose the charts, the colours and the layout, and reviewed and edited the text.
- Part 5: Claude proposed interaction options and wrote the feasibility tests and the annotated wireframes. We decided the interactions and polished the content of the dashboard.
- Part 6: Claude wrote the code of the dashboard (`build_dashboard.ipynb`, `browser_checks.ipynb`, `final_review.ipynb` and the pages `index.html`, `detail.html`, `accessibility.html`, `dashboard.css`, `dashboard.js`, `theme.js`) and a draft text explaining the files. We followed the implementation, made decisions along the way and at the end, and asked for more than 30 revisions before reaching the final version.
- Part 7: Claude gave the text its structure; the reflections are ours.
- All parts: formatting of the PDF files and of this report, and checks against the course guidelines.

How it was used: for more complex design decision Claude proposed two or three options with their reasons and we chose one (recorded in our decision log). How we reviewed it: we read and edited every text, re-ran the notebooks and checked the figures of the texts against their outputs, and opened and used the dashboard ourselves, asking for changes. Each part ends with a line on how AI was used in it.

```{=latex}
\newpage
```
