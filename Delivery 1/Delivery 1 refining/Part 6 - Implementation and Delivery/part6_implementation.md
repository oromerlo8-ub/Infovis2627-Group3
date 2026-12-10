# Part 6. Implementation and Delivery

Group 3: Guillem Calvo, Oscar Romero, Donato Fuejo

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

![Main screen: dark header band with the title, screen links and Night mode button, four key figures, a large line chart of guests per month for both hotels, a calendar heatmap of cancellations in five purple classes, a line chart of price, and the filter panel on the right.](images/main_screen.png)

*Figure 6.1. Main screen at first load, both hotels and all years, 1536 × 864 px. Source: dashboard/index.html; screenshot: final_review.ipynb.*

![Main screen used with the keyboard: a point of the guests chart has a blue-and-white focus ring, the other hotel's line is dimmed, a dark box shows the exact value, and October 2015 is marked in the three charts and written in the Selected month box.](images/main_screen_keyboard.png)

*Figure 6.2. Main screen used with the keyboard, with the focus ring, the value box and the linked month. Source: as Figure 6.1.*

![Main screen in night mode: dark page and chart boxes, the City Hotel line in sky blue and the Resort Hotel line in orange, the heatmap with the same five purple classes, and the filter panel.](images/main_screen_night.png)

*Figure 6.3. Main screen in night mode. Source: as Figure 6.1.*

![Detail screen at first load: four key figures, the dumbbell chart of the ten largest markets and Other, the world map of guests per country, the two box plots of nights and days booked ahead, and the filter panel with no country selected.](images/detail_screen.png)

*Figure 6.4. Detail screen at first load, with no country selected. Source: dashboard/detail.html; screenshot: final_review.ipynb.*

![Detail screen in night mode with United Kingdom selected: its row is highlighted in the dumbbell and the box plots with green striped boxes and a bold name, it is outlined in green on the map, and the panel shows its values.](images/detail_screen_night.png)

*Figure 6.5. Detail screen in night mode, United Kingdom selected. Source: as Figure 6.4.*

*Use of AI in this part: Claude made the code for the dashboard, and made a draft text that explained the files created. We followed Claude during the code implementations and made decisions on the go and at the end. More than 30 revisions were issued to Claude in order to arrive at the final version.*
