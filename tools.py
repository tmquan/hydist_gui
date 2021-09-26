import streamlit as st
import SessionState as ss
# not used as originally intended to be render on the page itself, but not able to do so.
# with open("website/assets/overall_100_topics_enhanced.html", 'r') as f:
#     html_string = f.read()

import os
import glob 
from natsort import natsorted

from data_2D import *

import plotly.figure_factory as ff
import plotly.graph_objects as go
import pandas as pd

import numpy as np

def write(session):
	st.title("Tools page with viewer")
	session = ss.get(Tools = None)

	# Parse the Outputs folder and take the list
	output_list = natsorted(glob.glob(os.path.join('core', 'Outputs/*')))
	output_list = [item.split("/")[-1] for item in output_list]
	# Create a dropdown menu
	opt_output_list = st.selectbox("Select results...", output_list)
	st.write('You selected:', opt_output_list)

	# Parse the index velocity
	vth_list = natsorted(glob.glob(os.path.join('core', 
										    	'Outputs', 
											    opt_output_list, 
											    'velocity', 
											    'VTH',
											    'v*.npy')))
	vth_cut_list = [item.split('_')[-1].split('.')[0] for item in vth_list]
	opt_cut_list = st.selectbox("Select time stamp...", vth_cut_list)
	st.write('You selected:', opt_cut_list)

	index = int(opt_cut_list) / 3600
	u_list = natsorted(glob.glob(os.path.join('core', 
										    	'Outputs', 
											    opt_output_list, 
											    'velocity', 
											    'VTH',
											    'u*.npy')))
	v_list = natsorted(glob.glob(os.path.join('core', 
										    	'Outputs', 
											    opt_output_list, 
											    'velocity', 
											    'VTH',
											    'v*.npy')))
	u = np.load(vth_list[index])
	v = np.load(vth_list[index])
	st.write('U shape:', u_list[index], u.shape)
	st.write('V shape:', v_list[index], v.shape)

	# Parse the h, z
	z_file = os.path.join('core', 'Input/', opt_output_list, 'bandodosau.txt')
	h_file = os.path.join('core', 'Input/', opt_output_list, 'bandodosau.txt')

	
	# Plot random chart plotly
	df = pd.read_csv("https://raw.githubusercontent.com/plotly/datasets/master/vortex.csv")
	fig = go.Figure(data = go.Cone(
		x=df['x'],
		y=df['y'],
		z=df['z'],
		u=df['u'],
		v=df['v'],
		w=df['w'],
		colorscale='Blues',
		sizemode="absolute",
		sizeref=40))
	fig.update_layout(scene=dict(aspectratio=dict(x=1, y=1, z=0.8),
								camera_eye=dict(x=1.2, y=1.2, z=0.6)))
	# fig.show()
	st.plotly_chart(fig, use_container_width=True)

	# # Add histogram data
	# x1 = np.random.randn(200) - 2
	# x2 = np.random.randn(200)
	# x3 = np.random.randn(200) + 2
	# # Group data together
	# hist_data = [x1, x2, x3]
	# group_labels = ['Group 1', 'Group 2', 'Group 3']
	# # Create distplot with custom bin_size
	# fig = ff.create_distplot(hist_data, group_labels, bin_size=[.1, .25, .5])
	# # Plot!
	# st.plotly_chart(fig, use_container_width=True)