# Part 5. Interaction Planning

Group 3: Guillem Calvo, Oscar Romero, Donato Fuejo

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

![Main screen wireframe with numbered marks: filters, reset, link, night mode, a dashed rule at the same month in both line charts and an outlined column in the heatmap, a tooltip and the Table buttons.](images/prototype_main_interactions.png)

*Figure 5.1. Main screen with interactions I1 to I6, I9 and I10. Source: our design; code: prototype_interactions.ipynb.*

![Detail screen wireframe with numbered marks: filters, reset, link, night mode, the selected country outlined in the dumbbell, the map and the box plots, a tooltip on the map, the sort toggle and the selected-country panel.](images/prototype_detail_interactions.png)

*Figure 5.2. Detail screen with interactions I1 to I4, I6, I7 and I8 to I10. Source: our design; code: prototype_interactions.ipynb.*

*Use of AI in this part: Claude proposed interaction options and wrote the feasibility tests and the annotated wireframes; we decided the interactions and made further polishing on the dashboard content.*
