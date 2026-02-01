# -*- coding: utf-8 -*-
"""
Created on Tue Jan 27 17:38:34 2026

@author: BBarsch
"""

import subprocess

file = "app.py"
#file = "app_plots.py"
#file = "app_profiler.py"
#file = "app_profiler_menus.py"


subprocess.Popen(
    ["streamlit", "run", file], shell=True
)number = st.slider("Pick a number", 1, 100)
st.write(f"You picked: {number}")
cd C:/Users/bonakele.dhlamini/Documents/CSS 2026 Day 3 streamlit/run_streamlit.py' --wdir
subprocess.Popen(["streamlit","run", file], shell = True
number = st.slider("Pick a number", 1, 100)
st.write(f"You picked: {number}")
number = st.slider("Pick a number", 1, 100)
st.write(f"You picked: {number}")
import streamlit as st
st.title("Title heading")
st.write("Hello, Streamlit!")
st.header("Number selection")
number = st.slider("Pick a number", 1, 100)
st.write(f"You picked: {number}")
# My Plot of data
import pandas as pd
import plotly.express as px
import streamlit as st
st.title("Title heading")
st.write("Hello, Streamlit!")
st.header("Sample Data")
data = pd.DataFrame({"x": [1, 2, 3], "y": [10, 20, 30]})
# Display the data in the Streamlit app
st.write(data)
# Create a Plotly figure
fig = px.line(data, x="x", y="y", title="Simple Plotly Example")
# Display the plot in the Streamlit app
st.plotly_chart(fig)
`app_profiler_menus.py`

