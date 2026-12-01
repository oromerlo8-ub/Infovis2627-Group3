# Acknowledgments

Group 3: Guillem Calvo, Oscar Romero, Donato Fuejo · Presentation and Visualization, Master in Fundamental Principles of Data Science, Universitat de Barcelona, 2026–2027.

## How the project was planned

Before any code was written, the group set up a folder of planning documents, `Claude instructions`, that Claude had to follow throughout the project. It is not part of this delivery, but it can be shown on request.

- `spec.md`: the goal of the project, the dataset and its known problems, what was already decided (tools, two screens, accessibility as a requirement, desktop or tablet only), what the group decides and the AI only proposes (audience, persona, questions, fields, cleaning rules, charts and interactions), and the quality criteria.
- `architecture.md`: the folder structure, the tools (pandas, Vega-Altair, plain HTML, CSS and JavaScript), which course material to read for each part, how the dashboard must open (by double-click, with no server), and how conflicts between the brief, the course and the skills are settled.
- `tasks.md`: the work split into phases, one per part of the brief, each task with a check that says when it is done; the tasks marked as group decisions could only be closed after the group chose among the options.
- `aiRules.md`: the rules for the AI: plan before acting, never change data by hand, propose two or three options and wait for the group's choice, record every decision and every use of AI in a decision log, say so when unsure instead of guessing, and stop and ask when the documents disagree.
- `skills/`: five guides from the course repository that set how the notebooks, the charts and the pages must be written: data-viz best practices, the DRACO design rules, accessible Jupyter notebooks, pattern rules for colour and heatmaps, and WCAG 2.2 accessibility.

Every decision of the group, and every deviation from these documents, was written in the decision log (`log.md`) with its date, the task, who decided and why.

## Data

- Hotel bookings: Antonio, N., de Almeida, A. and Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief*, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126 (file `Course information/hotel_bookings_dataset.csv`, provided by the course).
- World map: `data/external/world-110m.json`, TopoJSON from vega-datasets 3.2.1 (Natural Earth, 1:110 million).
- Country names: ISO 3166 names, checked in `Part 3 - Reflection and Adjustment/code/country_names.ipynb`.

## Software and reused code

- Python with pandas, matplotlib, Vega-Altair 6.2, vl-convert and Playwright (checks in a headless browser).
- Vega 6.2.0, Vega-Lite 6.4.1 and vega-embed 7.1.0, copied in `Part 6 - Implementation and Delivery/dashboard/lib/` with their BSD-3-Clause licences.
- Patterns reused as inspiration: the WAI-ARIA select-only combobox (country list), an SVG overlay for the keyboard focus ring, and the DRACO hard rules (draco-core v0.0.6, UW Interactive Data Lab, Dominik Moritz et al., 2019), checked by our own code.

## Use of AI

The only AI tool used was **Claude (Anthropic)**. Where it was used:

- Part 1: code of the exploration notebooks and of the cleaning script; a first draft of the text.
- Part 2: options for the persona and the questions; a draft of the text.
- Part 3: code that checks the country codes; a draft of the text.
- Part 4: code of the encoding checks and of the wireframes; chart options; a draft of the text.
- Part 5: code of the feasibility tests and of the annotated wireframes; interaction options; a draft of the text.
- Part 6: code of `build_dashboard.ipynb`, `browser_checks.ipynb` and `final_review.ipynb` and of the dashboard pages (`index.html`, `detail.html`, `accessibility.html`, `dashboard.css`, `dashboard.js`, `theme.js`); a draft of the text.
- Part 7: the structure of the text; the reflections are the group's.
- All parts: formatting of the PDF files and of the combined report, and checks against the course guidelines.

How it was used: for every design decision Claude proposed two or three options with their reasons and the group chose one (recorded in the group's decision log). How we reviewed it: we read and edited every text, re-ran the notebooks and checked the figures of the texts against their outputs, and opened and used the dashboard ourselves, asking for changes. Each part ends with a line on how AI was used in it.
