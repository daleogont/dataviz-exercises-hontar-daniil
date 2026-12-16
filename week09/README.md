# Week 9 — World Happiness Dashboard (Streamlit)

🔗 **Live app:** https://k2uappuglvaayvrbadcvvct.streamlit.app/

Interactive dashboard built with **Streamlit + Plotly** on the World Happiness Report 2023 data, deployed on Streamlit Community Cloud from this repo (`week09/app.py`).

## Files
| File | Purpose |
|---|---|
| `app.py` | The Streamlit app |
| `requirements.txt` | Packages installed by Streamlit Cloud (streamlit, pandas, plotly) |
| `world_happiness_2023.csv` | Dataset, stored next to the app so the deployed version can read it |

## Dashboard
- **Sidebar filters:** region and number of countries to show (top N)
- **KPI row:** number of countries, average score (vs the global average) and the happiest country
- **Chart 1:** happiest countries, sorted horizontal bar chart

## New visualization — gap to the global average
A horizontal bar chart showing how far each region's average happiness is **above or below the global average (5.81)**.

- **Diverging colour scale** (`RdBu`) centred at 0 with `color_continuous_midpoint=0`: blue means happier than average, red means less happy, white means the global average
- The **midpoint is labelled** with a black line and the annotation *"Global average = 5.81"*
- The **insight title** is generated from the data: Western Europe is +1.27 above the average and South Asia −2.19 below
- **Reacts to the filter:** *All Regions* shows one bar per region, and choosing a region shows that region's countries

## Screenshots

**Dashboard overview — KPIs and top-15 chart**

![Dashboard overview](screenshots/second_dashboard.png)

**New chart — happiness gap to the global average**

![Gap to global average](screenshots/first_dashboard.png)

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
