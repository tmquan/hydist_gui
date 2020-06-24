import streamlit as st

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



PAGES = OrderedDict({
    "Data_2D": data_2D,
    "Data_1D": data_1D,
    "Parameters": params,
    "Run": run,
    "Tools": tools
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
    "Parameters" : params_1D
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


def main():
    st.sidebar.title("Navigation")   
    if st.sidebar.checkbox("Data 2D"):
        data_2D_option = st.sidebar.selectbox("Input data 2D ",list(PAGES_2D.keys()))
        page = PAGES_2D[data_2D_option]
        with st.spinner("Loading Page ..."):
            page.write()
    if st.sidebar.checkbox("Data 1D"):
        data_1D_option = st.sidebar.selectbox("Input data 1D ",list(PAGES_1D.keys()))
        page = PAGES_1D[data_1D_option]
        with st.spinner("Loading Page ..."):
            page.write()
    if st.sidebar.checkbox("Parameters"):
        data_params_option = st.sidebar.selectbox("Input Prameters 2D ",list(PAGES_params.keys()))
        page = PAGES_params[data_params_option]
        with st.spinner("Loading Page ..."):
            page.write()


    if st.sidebar.checkbox("Run"):
        page = PAGES["Run"]
        with st.spinner("Loading page ..."):
            page.write()
            
    if st.sidebar.checkbox("Tools"):
        page = PAGES["Tools"]
        with st.spinner("Loading page ..."):    
            page.write()



    # page = PAGES[selection]
    # " Go to", list(PAGES.keys())
    # with st.spinner("Loading Page ..."):
    #     page.write()  # each page has a write function

if __name__ == "__main__":
    main()