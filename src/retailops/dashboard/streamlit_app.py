from __future__ import annotations
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; SRC=ROOT/'src'
if str(SRC) not in sys.path: sys.path.insert(0,str(SRC))
import streamlit as st, matplotlib.pyplot as plt
from retailops.optimization.staffing_optimizer import optimize_staffing, build_executive_summary
st.set_page_config(page_title='RetailOps Digital Twin',layout='wide')
st.title('RetailOps Digital Twin')
st.subheader('Checkout Staffing Decision-Support Optimizer')
st.write('Test cashier and self-checkout configurations using simulation and optimization.')
with st.sidebar:
    demand_per_hour=st.slider('Forecasted customers per hour',20,180,70,5)
    max_cashiers=st.slider('Maximum cashier lanes to test',1,8,5)
    max_machines=st.slider('Maximum self-checkout machines to test',2,12,8)
if st.button('Run Optimization',type='primary'):
    results=optimize_staffing(demand_per_hour=demand_per_hour,max_cashiers=max_cashiers,max_machines=max_machines); best=results.iloc[0].to_dict()
    st.success('Recommended Configuration Found')
    c1,c2,c3,c4=st.columns(4); c1.metric('Cashiers',int(best['cashiers'])); c2.metric('Self-Checkout',int(best['self_checkout_machines'])); c3.metric('Avg Wait',f"{best['avg_wait_minutes']} min"); c4.metric('Hourly Cost',f"${best['hourly_cost']:.2f}")
    st.subheader('Executive Summary'); st.write(build_executive_summary(best))
    st.subheader('Top Staffing Scenarios'); st.dataframe(results.head(10),use_container_width=True)
    chart=results.head(10).copy(); chart['scenario']=chart['cashiers'].astype(str)+' cashiers / '+chart['self_checkout_machines'].astype(str)+' machines'
    ax=chart.plot(kind='bar',x='scenario',y='hourly_cost',legend=False); ax.set_title('Cost of Top Staffing Scenarios'); ax.set_ylabel('Hourly Cost'); ax.set_xlabel('Scenario'); plt.xticks(rotation=45,ha='right'); plt.tight_layout(); st.pyplot(plt.gcf()); plt.close()
else: st.info('Choose scenario inputs from the sidebar, then click Run Optimization.')
