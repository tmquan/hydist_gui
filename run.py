import streamlit as st
from multiprocessing import Pool
import time
import pandas as pd
import numpy as np
import datetime
from streamlit.ScriptRunner import StopException, RerunException

time = st.empty()
time_start = st.empty()
time_stop = st.empty()


def write():
    start_date = st.date_input("Start date", datetime.date(2020, 01, 01))
    start_time = st.time_input('Start time', datetime.time(00, 00))
    stop_date = st.date_input("Stop date", datetime.date(2020, 12, 31))
    stop_time = st.time_input('Stop time', datetime.time(23, 59))
    st.write('Start date:', start_date)
    st.write('Stop date:', stop_date)
    hours = st.slider('hour', 1, 1000, 500)
    st.write('Simulated hours', hours)