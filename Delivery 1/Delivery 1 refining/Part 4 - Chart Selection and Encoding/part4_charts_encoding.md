# Part 4. Selection of Charts and Encoding

Group 3: Guillem Calvo, Oscar Romero, Donato Fuejo

## Charts for each question

We chose each chart by the function of its question in the Visual Vocabulary and preferred charts Natalia already knows, adding a less usual one only where it shows something a common chart cannot.

| Question | Function | Chart | What we show |
|---|---|---|---|
| Q1. Busiest months | Evolution over time | Line chart | Monthly guests of each hotel, July 2015 to August 2017 |
| Q5. Cancellations | Evolution over time | Calendar heatmap | % of bookings cancelled, one row per hotel and year |
| Q7. Nightly rate | Evolution over time | Line chart | Median price per night of each hotel |
| Q2. Guest origins | Ranking, spatial | Dumbbell or map | Each country's share of guests at each hotel |
| Q3. Travel season | Evolution over time | Ridgeline | % of each market's guests arriving each month |
| Q4. Length of stay | Distribution | Box plots | Median and spread of nights per stay |
| Q6. Booking lead time | Distribution | Box plots | Median and spread of days booked ahead |

## Encoding, preattentive attributes and Gestalt

Every main value is read by position or length, the most accurate channels of the course: the height of the lines in C1 and C3, the place of each dot in the dumbbell, the boxes along a common axis, and the height of each ridge above its own baseline, on one scale for all markets. Colour hue is a preattentive attribute, so we use it for categories only: blue for the City Hotel and vermilion for the Resort Hotel (Okabe–Ito), and bluish green for the selected country. Because Natalia has deuteranopia and the two hotel colours have almost the same lightness, each hotel also has its own line style, point shape and direct label (redundant coding). The line charts label each line at its end instead of using a legend, so there is no going back and forth to a key. The selected country pops out through several attributes at once: green, a thicker outline, a bold name, a band behind its row and stripes in the boxes, so colour is never the only cue. No chart uses size, and nothing is animated.

Order also encodes: months follow the calendar, and countries are sorted by guests (or A to Z) with Other last, in the same order in the dumbbell, the ridgeline and both box plots, so each country keeps its row.

Gestalt laws organise the screens. By proximity, the cancellation heatmap and the price chart sit under the guests chart and share its months, and the box plots share the country order of the dumbbell. By similarity, both hotels keep the same colour and style in every chart and on both screens. Connectedness joins the months of a line and the two dots of a country in the dumbbell; enclosure groups each chart in its card and marks the linked month with an outline. The guests chart is the focal point of the main screen, with 46% of its area.

## Colour in the heatmap

Colour is the weakest channel for a quantity, so in the heatmap it follows the course's rule: lightness of a single hue, darker meaning more. We use five ColorBrewer Purples classes (below 20% to 50% or more), clearly different in lightness, kept identical in the night theme so that "darker" never changes meaning, and we label every cell with its class (<20, ∼25, ∼35, ∼45 or ≥50), so the class can be read without comparing colours. The colour shows the pattern at a glance; the exact value is in the tooltip and the table. This replaces the first version (seven very similar purples, reversed at night, with dots), which was hard to read.

## The map

The map uses the Equal Earth projection, which keeps country areas true. Guest numbers are very skewed, so its single blue hue has five classes, one per power of ten (1 to 9 up to 10,000 or more), darker meaning more; grey means no guests.

## Prototype and how it answers the questions

Both screens share one frame (Figures 1 and 2): title, four key figures, a filter panel and a footer with the source. On the main screen Natalia reads Q1 in the large line chart and relates it to Q5 and Q7 in the two charts below, which share its months. On the detail screen the dumbbell answers Q2 (or the map, in the same box), the ridgeline answers Q3 by showing every market's season at once, and the box plots answer Q4 and Q6. No screen shows more than three charts, following the cognitive accessibility limits. We checked both themes with simulated deuteranopia (Figure 3): the hotel and selection colours reach 3:1 against their background, and all charts pass the DRACO design checks that apply to them.

## Figures

![Wireframe of the main screen: header, four KPI boxes, a large line chart, a calendar heatmap with the class written in each cell and a smaller line chart, and a filter panel on the right.](images/lowfi_main_screen.png)

*Figure 1. Our main screen layout at 1536 × 864 pixels.*

![Wireframe of the detail screen: header, four KPI boxes, a dumbbell chart with Chart and Map buttons, a ridgeline with one row per market, two box plots side by side, and a filter panel with the selected country.](images/lowfi_detail_screen.png)

*Figure 2. Our layout for exploring guest origins and comparing markets.*

![Colour swatches of the dashboard with contrast ratios, in the light and night themes, with normal vision and with simulated deuteranopia, and the five heatmap classes.](images/palette_check.png)

*Figure 3. Hotel colours and heatmap classes in light and night mode, including simulated deuteranopia.*

*Use of AI in this part: Claude (Anthropic) proposed chart options and wrote the code of the encoding checks and the wireframes; the group chose the charts, the colours and the layout, and reviewed and edited the text.*
