import SessionState as ss
import streamlit as st
import zipfile
import os

# import plotly_express as px
# import numpy as np
# from data_2D import *
import os
import glob
from natsort import natsorted
def write(session):
    if st.checkbox('Check here to upload a new dataset'):
        upload_file = st.file_uploader("Upload zip file of initial data")
        if upload_file is not None:
            # st.write(upload_file)
            session.uploadFile = upload_file is not None
            #   parsing zip file
            with zipfile.ZipFile(upload_file, 'r') as zip_ref:
                zip_ref.extractall('data/cache/')
            # uploaded = zipfile.ZipFile(upload_file, 'w')
            # uploaded.write('data/Input/my_file.txt')
            # st.write('You uploaded `%s`' % uploaded)

            uploaded = natsorted(glob.glob('data\cache\*'))
            session.listUploadedFiles = uploaded
            for f in uploaded:
                st.write('You uploaded `%s`' % f)
       