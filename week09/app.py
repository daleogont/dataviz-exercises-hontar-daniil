import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# Page configuration, title and data source
st.set_page_config(page_title="World Happiness Report", page_icon="🌐", layout='wide')
st.title("🌍 World Happiness Dashboard")
st.caption("Source: World Happiness Report 2023 | Kaggle")

# Data Ingestion — CSV sits next to app.py (needed for Streamlit Community Cloud)
DATA = Path(__file__).resolve().parent / "world_happiness_2023.csv"
df = pd.read_csv(DATA)

df.columns = ['Country', 'Region', 'Score', 'GDP', 'Social_Support',
              'Life_Expectancy', 'Freedom', 'Generosity', 'Corruption']

global_avg = df['Score'].mean()

# Side bar filters
with st.sidebar:
    st.header("Filters")
    regions = ['All Regions'] + sorted(df['Region'].unique().tolist())
    selected_region = st.selectbox("Region", regions)
    top_n = st.slider("Show top N", 5, 25, 15)


# filter data by region and top_n
filtered = df if selected_region == 'All Regions' else df[df['Region'] == selected_region]
top = filtered.nlargest(top_n, 'Score').sort_values('Score')

# KPI row
col1, col2, col3 = st.columns(3)
col1.metric("Countries", len(filtered))
col2.metric("Avg Score", f"{filtered['Score'].mean():.2f}",
            f"{filtered['Score'].mean() - global_avg:+.2f} vs global")
col3.metric("Happiest", filtered.nlargest(1, 'Score')['Country'].values[0])

st.divider()

# ── Chart 1: top N bar chart (from the lecture) ──────────────────────────────
fig = px.bar(top, x='Score', y='Country', orientation='h',
             labels={'Score': 'Happiness Score (0–10)', 'Country': ''},
             template='plotly_white',
             title=f'Happiest {len(top)} Countries in 2023 - {selected_region}',
             height=600)

fig.update_layout(title_font=dict(family='Arial', size=13, color='slategrey'),
                  xaxis=dict(range=[0, 8.0]))

st.plotly_chart(fig, width='stretch')

st.divider()

# ── Chart 2 (NEW): diverging chart — above / below the global average ───────
# All Regions -> one bar per region; one region selected -> one bar per country
if selected_region == 'All Regions':
    gap = df.groupby('Region')['Score'].mean().reset_index().rename(columns={'Region': 'Name'})
    level = 'region'
else:
    gap = filtered[['Country', 'Score']].rename(columns={'Country': 'Name'})
    level = 'country'

gap['Gap'] = gap['Score'] - global_avg
gap = gap.sort_values('Gap')

best, worst = gap.iloc[-1], gap.iloc[0]

fig2 = px.bar(gap, x='Gap', y='Name', orientation='h',
              color='Gap',
              color_continuous_scale='RdBu',          # diverging: red = below, blue = above
              color_continuous_midpoint=0,            # white = global average
              hover_data={'Score': ':.2f', 'Gap': ':+.2f'},
              labels={'Gap': 'Difference from global average', 'Name': ''},
              template='plotly_white',
              title=(f'{best["Name"]} is {best["Gap"]:+.2f} points vs the global average, '
                     f'{worst["Name"]} {worst["Gap"]:+.2f} — happiness gap by {level}'),
              height=max(400, 28 * len(gap)))

# Midpoint line + annotation
fig2.add_vline(x=0, line_color='black', line_width=1)
fig2.add_annotation(x=0, y=1.02, yref='paper', showarrow=False, yanchor='bottom',
                    text=f'Global average = {global_avg:.2f}',
                    font=dict(size=12, color='black'))

fig2.update_layout(title_font=dict(family='Arial', size=13, color='slategrey'),
                   coloraxis_showscale=False,
                   xaxis=dict(zeroline=False),
                   margin=dict(t=80))

st.plotly_chart(fig2, width='stretch')

st.caption("Blue = happier than the global average · Red = less happy than the global average")

st.divider()
st.caption("Built with Streamlit + Plotly")
