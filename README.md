# RoadReady — Replit import package

This package carries forward the existing mobile-first interactive HTML prototype and its supporting data/model files.

## Current prototype status
- The browser interface is `index.html` and is self-contained.
- The dashboard uses historical Peterborough Airport ECCC daily observations for 2005 embedded in the HTML.
- `data/en_climate_daily_ON_6166418_2005_P1D.csv` is the original source dataset.
- `model/roadready_risk_engine_v0_3.py` is the exploratory Python sensitivity engine.
- The six road segments and their scores are illustrative placeholders, not measured street conditions.
- No live weather feed or municipal treatment records are connected.
- The model is exploratory and must not be used for operational road-safety decisions or as a guarantee of vehicle protection.

## Replit
Import this ZIP as an existing project. For the first pass, ask Replit Agent to inspect the project and run the existing web prototype without redesigning it or changing its risk assumptions. Keep the model engine separate from the user interface as the project develops.
