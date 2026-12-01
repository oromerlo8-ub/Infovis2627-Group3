# Part 5. Interaction Planning

Group 3: Guillem Calvo, Oscar Romero, Donato Fuejo

## Principles

Interaction lets Natalia choose what to see, but every action has a cognitive cost: she must decide what to do and find her place again after the view changes (course 07). We therefore kept only interactions that serve one of her seven questions, organised them with Shneiderman's mantra, "overview first, zoom and filter, then details on demand", and classified each one with the course's three types: manipulation of the data or encoding, exploration and navigation, and problem solving. Each interaction is described by its objective, trigger and action, and has a keyboard equivalent.

| # | Interaction | Course type | Mantra step |
|---|---|---|---|
| I1 | Hotel filter | Manipulation: filter | Zoom and filter |
| I2 | Year filter | Manipulation: filter | Zoom and filter |
| I3 | Filters kept between screens | Exploration: navigation | Overview first |
| I4 | Reset filters | Manipulation: filter | Zoom and filter |
| I5 | Linked month highlight | Problem solving: linked views | Details on demand |
| I6 | Tooltips | Problem solving: details on demand | Details on demand |
| I7 | Select a country | Problem solving: linked views | Details on demand |
| I8 | Chart / Map switch | Manipulation: change style | Overview first |
| I9 | Sort toggle | Manipulation: order | Zoom and filter |
| I10 | Table view | Problem solving: details on demand | Details on demand |
| I11 | Night mode | Manipulation: change style | Customisation |

## Interactions between charts

The hotel and year filters (I1, I2) have the objective of comparing one destination or one season at a time; the trigger is a radio button or a list, and the action updates every key figure and chart of the screen. The link to the other screen carries them (I3), so Natalia does not have to remember and repeat her choice, and a reset button (I4) is always visible as a safe way back. The year labels name the partial years, "2015 (Jul–Dec)" and "2017 (Jan–Aug)", so they are not compared with 2016 by mistake.

On the main screen, the linked month (I5) relates guests, cancellations and price of the same month (Q1, Q5, Q7): pointing at a month, or reaching it with the arrow keys, marks it in the three charts with a rule or an outline and writes its values in the filter panel. On the detail screen, selecting a country (I7) follows one market through Q2, Q3, Q4 and Q6: a click on a dot, ridge, box or country of the map, on a country's name or anywhere on its row, the list, or Previous and Next highlight it in every chart and key figure, and a second click or "No country" clears it. Both screens open with no month or country selected, so the overview comes first.

## Interactions inside each chart

Tooltips (I6) give exact values with units without crowding the charts, also for a mark reached with the keyboard. The sort toggle (I9) orders the countries of the four country charts by guests, to see the ranking, or alphabetically, to find a known country quickly. The Chart / Map switch (I8) changes how the countries are shown, as a dumbbell or as a map, in the same box, so the screen never shows more than three charts. Each chart has a Table button (I10) with its exact values, useful for screen readers and for copying numbers into the report, and the night mode (I11) adapts the colours to low vision and glare.

## Interactions we rejected

There is no animation: comparing frames of an animated chart relies on memory and suffers from change blindness, so the animated bubbles of our first version were replaced by a static ridgeline that shows every month of every market at once. Zoom, pan and brushing were rejected because no chart shows more than 26 months or 12 countries, so everything already fits the screen, and drag or drill down would break the shared country order or need fields we left out in Part 3.

## Feasibility

Every chart feature was built in a small Vega-Altair test and compiled to SVG; the switch, tables, reset and links need only HTML. Because each chart is embedded separately, with its own alternative text, selections are passed between charts with a few lines of JavaScript, built and tested in Part 6. Figures 1 and 2 show where each interaction appears.

## Figures

![Main screen wireframe with numbered marks: filters, reset, link, night mode, a dashed rule at the same month in both line charts and an outlined column in the heatmap, a tooltip and the Table buttons.](images/prototype_main_interactions.png)

*Figure 1. Main screen with interactions I1 to I6, I10 and I11. Source: our design; code: prototype_interactions.ipynb.*

![Detail screen wireframe with numbered marks: filters, reset, link, night mode, the selected country outlined in the dumbbell, the ridgeline and the box plots, a tooltip on a ridge, the Chart and Map switch, the sort toggle and the selected-country panel.](images/prototype_detail_interactions.png)

*Figure 2. Detail screen with interactions I1 to I4 and I6 to I11. Source: our design; code: prototype_interactions.ipynb.*

*Use of AI in this part: Claude (Anthropic) proposed interaction options and wrote the feasibility tests and the annotated wireframes; the group chose the interactions and removed the animation after the teacher's feedback, and reviewed and edited the text.*
