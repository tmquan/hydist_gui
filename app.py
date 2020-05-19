import streamlit as st
import numpy as np
import os
import pandas as pd 
import plotly_express as px
# Add a selectbox to the sidebar:
add_selectbox = st.sidebar.selectbox(
    'Available options',
    ('Data', 
     'Parameters', 
     'Run', 
     'Tools', 
     )
)

def parse_txt(filename, filetype='matrix'):
    if filetype == 'matrix':
        mat = np.loadtxt(filename)
        mat = np.transpose(mat)
        mat = np.flip(mat, 1)
        mat = np.pad(mat, ((1, 2), (1, 2)), 'edge')
        print(filename, mat.shape)
        return mat
    elif filetype == 'boundary':
        array = np.transpose(np.loadtxt(filename))
        return array


# map_topo = parse_txt(os.path.join(data_dir, 'bandodosau.txt'), filetype='matrix')
# print(map_topo.shape)
# fig_map_topo = px.imshow(np.transpose(map_topo),
#                          color_continuous_scale='Blues',
#                          origin='lower',
#                          width=500)


uploaded_file = st.file_uploader("Choose a txt file", type="txt")
if uploaded_file is not None:
	# data = pd.read_csv(uploaded_file)
	map_ = parse_txt(uploaded_file, filetype='matrix')
	print(map_.shape)
	fig_map_ = px.imshow(np.transpose(map_),
                         color_continuous_scale='Blues',
                         origin='lower',
                         width=500)
	# st.write(data)
	
# # Add a slider to the sidebar:
# add_slider = st.sidebar.slider(
#     'Select a range of values',
#     0.0, 100.0, (25.0, 75.0)
# )