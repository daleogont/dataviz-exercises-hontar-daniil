# Week 10 — CO2 Emissions Explorer (Streamlit)

🔗 **Live app:** https://dataviz-exercises-hontar-daniil-week10.streamlit.app

Interactive CO2 dashboard built with **Streamlit + Plotly** on Our World in Data emissions for 2000–2022, deployed on Streamlit Community Cloud from this repo (`week10/app.py`).

## Files
| File | Purpose |
|---|---|
| `app.py` | The Streamlit app (based on the lecture 10 dashboard) |
| `requirements.txt` | Packages installed by Streamlit Cloud (streamlit, pandas, plotly) |
| `co2_emissions.csv` | Dataset, stored next to the app so the deployed version can read it |

## Filters (all in the sidebar)
- **Region → Countries:** chained filters, so the region narrows the country list
- **Year range:** two-handle slider
- **Metric:** total CO2 (Mt) or CO2 per capita
- If no country is selected, the app shows `st.warning()` and `st.stop()` instead of an empty chart
- A caption above the KPIs shows the current selection
- `@st.cache_data` loads the CSV once instead of on every interaction

## What I added — KPI row
Three `st.metric` boxes in `st.columns(3)` above the charts. All of them are calculated on the **filtered** data, so they react to every filter:

| KPI | Value | Delta |
|---|---|---|
| **Total CO2 in the last year** | Sum across the selected countries | Number of countries combined |
| **Change first → last year** | % change in total CO2 | Change in Mt, red when emissions rise (`delta_color="inverse"`) |
| **Top emitter in the last year** | Country with the highest emissions | Its Mt and its share of the selection |

I also replaced the deprecated `use_container_width=True` with `width='stretch'`.

## Screenshots

**Default view — Australia, Brazil, Canada (2000–2022)**

![Default view](screenshots/01_default_view.png)

**China, India and the United States — total CO2**

![US, China, India total](screenshots/02_us_china_india_total.png)

**Same countries — CO2 per capita metric**

![Per capita metric](screenshots/03_per_capita_metric.png)

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
