# Week 11 — Superstore Performance (multi-page Streamlit dashboard)

🔗 **Live app:** https://dataviz-exercises-hontar-daniil-week11.streamlit.app

A multi-page, multi-tab dashboard built with **Streamlit + Plotly** on the Superstore dataset (2014–2017), deployed on Streamlit Community Cloud from this repo (`week11/app.py`).

**Who:** regional sales managers in their monthly review · **What:** is the business healthy, where is margin leaking, and what to change in pricing and discounts · **How:** explored on their own, so the design follows the *squiggle*: down (why?), sideways (another angle) and back up (does it matter?).

## Structure
```
week11/
  app.py              ← entry point: page config + st.navigation (Monitor / Diagnose)
  utils.py            ← cached load_data() + kpis() shared by every page
  pages/
    overview.py       ← Monitor:  How is the business performing?
    products.py       ← Diagnose: Which products make and lose money?
    discounts.py      ← Diagnose: How do discounts affect profit?   (NEW)
  requirements.txt
  superstore.csv
```
- **Pages** are DOWN steps, so each one is a new level of detail. **Tabs** are SIDEWAYS steps: the same level of detail seen from another angle.
- Navigation sits at the top (`position='top'`), which keeps the sidebar free for filters.
- KPI deltas use CVD-safe colours: blue means good, orange means needs attention.

## What I added

### Task 1 — "Where" tab on the Overview
A new tab between *Over time* and *Who*, with two columns for the latest year (2017):
- **Left (wider):** a choropleth of **profit margin by state**. The diverging orange–white–blue scale is symmetric around 0, so white is exactly break-even. Colorado, Texas, Illinois and Pennsylvania lose money.
- **Right:** a horizontal bar of **profit margin by region**, sorted with the highest on top (West 17.5%, East 15.6%, South 7.2%, Central 5.1%). Bars are blue for profit and orange for a loss.
- Neutral titles are built from the data, e.g. *"Profit margin by state, 2017"*.

### Task 2 — New page: "How do discounts affect profit?"
Registered in `app.py` under **Diagnose**, with a KPI band (`st.columns(3)`, `border=True`):
| KPI | Value | Delta |
|---|---|---|
| Sales sold at a discount | **53%** | $1,209,292 of $2,297,201 |
| Margin on discounted lines | **−2.9%** | −32.4 pts vs full-price lines (29.5%) |
| Loss-making order lines | **1,871** | 19% of 9,994 lines |

These figures match the lecture's squiggle: more than half of sales are discounted, and discounted lines lose money overall.

## Screenshots

**Overview — KPI band and "Over time" tab**

![Overview over time](screenshots/01_overview_over_time.png)

**Overview — new "Where" tab**

![Overview where](screenshots/02_overview_where.png)

**Overview — "Who" tab**

![Overview who](screenshots/03_overview_who.png)

**Products page**

![Products](screenshots/04_products.png)

**New Discounts page — KPI band**

![Discounts KPIs](screenshots/05_discounts_kpis.png)

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
