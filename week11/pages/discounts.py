# pages/discounts.py — Diagnose: "How do discounts affect profit?"
# Squiggle: one level further DOWN from products, to single order lines
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"

discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]
disc, full = kpis(discounted), kpis(full_price)      # same margin definition as every page

share_discounted = disc['sales'] / df['sales'].sum()
margin_gap = (disc['margin'] - full['margin']) * 100  # percentage points
loss_lines = (df['profit'] < 0).sum()

st.title('How do discounts affect profit?')
st.caption(f'All Superstore order lines, {period}. A line is discounted when discount > 0.')

# KPI band — the page's question in three numbers
c1, c2, c3 = st.columns(3)
c1.metric('Sales sold at a discount', f'{share_discounted:.0%}',
          f"${disc['sales']:,.0f} of ${df['sales'].sum():,.0f}", delta_color='gray',
          border=True, height='stretch')
# delta starts with '-' when the gap is negative -> down arrow
c2.metric('Margin on discounted lines', f"{disc['margin']:.1%}",
          f"{margin_gap:+.1f} pts vs full price ({full['margin']:.1%})",
          delta_color='blue' if margin_gap >= 0 else 'orange',
          border=True, height='stretch')
c3.metric('Loss-making order lines', f'{loss_lines:,}',
          f'{loss_lines / len(df):.0%} of {len(df):,} lines', delta_color='gray',
          border=True, height='stretch')
