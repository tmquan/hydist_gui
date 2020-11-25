import SessionState as ss
import streamlit as st
import zipfile

# import plotly_express as px
# import numpy as np
# from data_2D import *
import os
import glob
from natsort import natsorted
def write(session):
    upload_file = st.file_uploader("Upload zip file of initial data")
    if upload_file is not None:
        # st.write(upload_file)
        session.uploadFile = upload_file

        #   parsing zip file
        with zipfile.ZipFile(upload_file, 'r') as zip_ref:
            zip_ref.extractall('data/cache/')
        # uploaded = zipfile.ZipFile(upload_file, 'w')
        # uploaded.write('data/Input/my_file.txt')
        # st.write('You uploaded `%s`' % uploaded)

        uploaded = natsorted(glob.glob('data/cache/*'))
        for f in uploaded:
            st.write('You uploaded `%s`' % f)
        # #TopoMap
        # dat_topo = uploaded.read('bandodosau.txt')
        # # print(dataMapTopo)
        # # fig_map_topo = px.imshow(np.transpose(dataMapTopo),
        # #                              labels=dict(color=" [m]"),
        # #                              origin='lower',
        # #                              width=500)
        # # st.plotly_chart(fig_map_topo)
        # map_topo = parse_txt(dat_topo, filetype='matrix')
        # print(map_topo.shape)
        # fig_map_topo = px.imshow(np.transpose(map_topo),
        #                          color_continuous_scale=option_topo,
        #                          origin='lower',
        #                          width=500)
        # st.plotly_chart(fig_map_topo)
         

