import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --- Page configuration and title (must be the first Streamlit command) ------
st.set_page_config(page_title="CO2 Emissions Dashboard", page_icon="🌱", layout="wide")
st.title("🌱 CO2 Emissions Explorer")
st.caption("Source: [Our World in Data — CO₂ emissions](https://ourworldindata.org/co2-emissions)")


# --- Data ingestion -----------------------------------------------------------
# @st.cache_data: the CSV is read once and reused on every rerun (widget click)
@st.cache_data
def load_data():
    here = Path(__file__).resolve().parent
    # CSV next to the app (week10/), otherwise in data/ at the repo root
    path = here / 'co2_emissions.csv'
    if not path.exists():
        path = here.parent / 'data' / 'co2_emissions.csv'
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Year'].astype(str) + '-01-01')
    return df

df = load_data()


# --- Sidebar: all filters in one place ----------------------------------------
# Chained: Region -> Countries, then year range and metric
with st.sidebar:
    st.header("Filters")

    regions = ['All regions'] + sorted(df['Region'].unique())
    selected_region = st.selectbox(label="Region", options=regions)

    if selected_region == 'All regions':
        country_options = sorted(df['Country'].unique())
    else:
        country_options = sorted(df[df['Region'] == selected_region]['Country'].unique())

    selected_countries = st.multiselect(
        label="Countries",
        options=country_options,
        default=country_options[:3])
    # empty selection -> warning instead of an empty chart
    if not selected_countries:
        st.warning("Select at least one country.")
        st.stop()

    # tuple default -> two-handle range slider
    year_range = st.slider(
        label="Year range",
        min_value=int(df['Year'].min()),
        max_value=int(df['Year'].max()),
        value=(2000, 2022))

    st.divider()
    metric = st.radio("Metric", ["Total CO2 (Mt)", "CO2 per capita"])


# --- Filter data ----------------------------------------------------------------
filtered = (df[df['Country'].isin(selected_countries)]
            .query("@year_range[0] <= Year <= @year_range[1]"))

y_col = 'CO2_Mt' if metric == "Total CO2 (Mt)" else 'CO2_per_capita'
y_label = 'CO2 Emissions (Mt)' if y_col == 'CO2_Mt' else 'CO2 per Capita'

# show current selection
st.caption(f"{len(selected_countries)} countries | {selected_region} | "
           f"{year_range[0]}–{year_range[1]} | {metric}")


# --- KPI row (NEW) ---------------------------------------------------------------
first_year = int(filtered['Year'].min())
last_year = int(filtered['Year'].max())

# total CO2 per year, summed across the selected countries
yearly_total = filtered.groupby('Year')['CO2_Mt'].sum()
total_first = yearly_total.loc[first_year]
total_last = yearly_total.loc[last_year]
pct_change = (total_last / total_first - 1) * 100

# country with the highest emissions in the last year
last_rows = filtered[filtered['Year'] == last_year]
top = last_rows.loc[last_rows['CO2_Mt'].idxmax()]
top_share = top['CO2_Mt'] / total_last * 100

k1, k2, k3 = st.columns(3)
k1.metric(f"Total CO2 in {last_year}",
          f"{total_last:,.0f} Mt",
          f"{len(selected_countries)} countries combined", delta_color="off")
k2.metric(f"Change {first_year} → {last_year}",
          f"{pct_change:+.1f}%",
          f"{total_last - total_first:+,.0f} Mt",
          delta_color="inverse")          # more CO2 = red, less CO2 = green
k3.metric(f"Top emitter in {last_year}",
          top['Country'],
          f"{top['CO2_Mt']:,.0f} Mt · {top_share:.0f}% of selection", delta_color="off")

st.divider()


# --- Charts ------------------------------------------------------------------------
col1, col2 = st.columns(2)
with col1:
    fig1 = px.line(filtered, x='Year', y=y_col, color='Country',
                   labels={y_col: y_label},
                   title=f'{metric} over time',
                   template='plotly_white',
                   hover_name='Country', hover_data={'Country': False},
                   color_discrete_sequence=px.colors.qualitative.Safe)
    fig1.update_layout(font=dict(family='Arial'),
                       xaxis=dict(title=''),
                       showlegend=False)
    st.plotly_chart(fig1, width='stretch')

with col2:
    latest = filtered[filtered['Year'] == last_year].sort_values(y_col)
    fig2 = px.bar(latest, x=y_col, y='Country', orientation='h',
                  color_discrete_sequence=['#2E75B6'], labels={y_col: y_label},
                  title=f"{last_year} ranking",
                  template='plotly_white')
    fig2.update_layout(font=dict(family='Arial'),
                       xaxis=dict(range=[0, latest[y_col].max() * 1.15]))
    fig2.update_traces(marker_line_width=0)
    st.plotly_chart(fig2, width='stretch')

st.divider()
st.caption("Built with Streamlit + Plotly")
