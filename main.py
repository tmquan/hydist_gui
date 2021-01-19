import streamlit as st
import SessionState as ss
import data_2D
#import data
import params
import run
import tools
import data_1D
# from ordereddict import OrderedDict
import sys
if sys.version_info > (2, 7):
    from collections import OrderedDict
else:
    from ordereddict import OrderedDict
#PAGES_1D
import initial_maps_1D
import boundaries_1D
import sed_bound_1D
import params_1D
#PAGES_2D
import initial_maps_2D
import boundaries_2D
import sed_bound_2D
#PAGES_params
import part_dens
import M
import v
import epsilon
import mass_dens
import crit_FS
import crit_tod
import crit_toe
import dm

import dashboard

import uploadData

#PAGES_rf
import interval_time
import critFS
import Tolerance

import SessionState as ss


PAGES = OrderedDict({
    "Data_2D": data_2D,
    "Data_1D": data_1D,
    "Parameters": params,
    "Run": run,
    "Tools": tools,
    "Upload": uploadData
    #"Data": data
})

PAGES_2D = OrderedDict({
    "Initial Maps": initial_maps_2D,
    "Boundaries": boundaries_2D,
    "Sediment Boundaries" : sed_bound_2D
})

PAGES_1D = OrderedDict({
    "Initial Maps": initial_maps_1D,
    "Boundaries": boundaries_1D,
    "Sediment Boundaries" : sed_bound_1D,
    # "Parameters" : params_1D
})

PAGES_params = OrderedDict({
    "Mean mass density of particles" : part_dens,                       #2600
    "Void ratio of sediment" : epsilon,                                 #0.4
    "Mean diameter of sediment" : dm,                                   #0.0001
    "Critical bed shear stress for deposition at bottom" : crit_toe,    #0.28
    "Critical bed shear stress for erosion at bottom" : crit_tod,       #0.02
    "Sediment size-depended coefficient" : M,                           #0.00004
    "Kinematic viscosity coefficient " : v,                             #1.01e-6    
    "Mass density of water" : mass_dens,                                #1000    
    "Critical Factor of Safty Value " : crit_FS                         #1.114
})

PAGES_rf = ({
    "Calculating every ... ": interval_time,
    "Critical Factor of Safety ": critFS,
    "Tolerance of Convergence Algorithm": Tolerance
    })

def main():
    session = ss.SessionState()
    # session_data_2D = ss.SessionState()
    # session_tools = ss.SessionState()
    # session_data_1D = ss.SessionState()
    # session_run = ss.SessionState()
    # session_params = ss.SessionState()

    # session = ss.get(data_2D = None, data_1D = None,
    #                  Parameters = None, Run = None,
    #                  Tools = None)

    session = ss.get()  

    st.sidebar.title("HYDIST")
    option_page = st.sidebar.radio("",("Upload Data", "Data 2D", "Data 1D", "Parameters", "River-bank Failure", "Tools", "Run", "Dashboard"))   
    
    if option_page == "Upload Data":
        page = PAGES["Upload"]
        with st.spinner("Loading page ..."):    
            page.write(session)

    if option_page == "Data 2D":
        data_2D_option = st.sidebar.radio("Input data 2D ",list(PAGES_2D.keys()))
        page = PAGES_2D[data_2D_option]
        with st.spinner("Loading Page ..."):
            page.write(session)
        # session.data_2D = session_data_2D

    if option_page == "Data 1D":
        data_1D_option = st.sidebar.radio("Input data 1D ",list(PAGES_1D.keys()))
        page = PAGES_1D[data_1D_option]
        with st.spinner("Loading Page ..."):
            page.write(session)
        # session.data_1D = session_data_1D
    
    if option_page == "Parameters":
        data_params_option = st.sidebar.radio("Input Prameters 2D ",list(PAGES_params.keys()))
        page = PAGES_params[data_params_option]
        with st.spinner("Loading Page ..."):
            page.write(session)
        # session.Parameters = session_params

    if option_page == "River-bank Failure":
        data_rf_option = st.sidebar.radio("Input River-bank Failure Properties ",list(PAGES_rf.keys()))
        page = PAGES_rf[data_rf_option]
        with st.spinner("Loading Page ..."):
            page.write(session)
    
    if option_page == "Run":
        page = PAGES["Run"]
        with st.spinner("Loading page ..."):
            page.write(session)
        # session.Run = session_run

    if option_page == "Tools":
        page = PAGES["Tools"]
        with st.spinner("Loading page ..."):    
            page.write(session)
        # session.Tools = session_tools

    if option_page == "Dashboard":
        dashboard.write(session)
    # page = PAGES[selection]
    # " Go to", list(PAGES.keys())
    # with st.spinner("Loading Page ..."):
    #     page.write()  # each page has a write function

if __name__ == "__main__":
    main()