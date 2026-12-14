# NutriPlan

A food, nutrition and fitness planner in vanilla JavaScript: browse recipes, look up packaged products by name or barcode, and keep a daily food log with a weekly chart.

**Live demo:** https://islamam112006-hash.github.io/NutriPlan/

## Features

- Meal browsing with categories, cuisines, search and a recipe grid
- Recipe details with ingredients, measures and a nutrition breakdown per serving
- Product scanner that searches Open Food Facts by name or barcode and filters by Nutri-Score
- Food log: log a meal with a serving count, see the day's totals, and a weekly calories chart
- Logged items and favourites are kept in `localStorage`
- Loading, empty and error states for every API call

## Tech

- HTML, CSS and vanilla JavaScript with ES modules (`src/js/api`, `src/js/state`, `src/js/ui`)
- TheMealDB for recipes, Open Food Facts for products, and a nutrition analysis API
- Plotly for the weekly chart

## Run it

Serve the folder with any static server, for example `python3 serve.py`, then open the URL it prints. The scripts are ES modules, so opening `index.html` straight from disk will not work.

Note: the HTML and CSS come from the course starter project; this repo holds the JavaScript implementation.
