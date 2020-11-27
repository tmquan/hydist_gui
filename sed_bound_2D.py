import os
import streamlit as st
import numpy as np
import plotly_express as px
import plotly.graph_objects as go
import SessionState as ss
# not used as originally intended to be render on the page itself, but not able to do so.
# with open("website/assets/overall_100_topics_enhanced.html", 'r') as f:
#     html_string = f.read()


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


def write(session):
    st.title("Data 2D page")
    ########################################################
    ###        SEDIMENT CONCENTRATION                    ###
    ########################################################
    st.latex('3. Sediment~Boundaries')
    # session = ss.get(
    #     isFSUpBndry = False, fsUpBndryData = None,
    #     isFSBotBndry = False, fsBotBndryData = None,
    #     isFSLeftBndry = False, fsLeftBndryData = None,
    #     isFSRightBndry = False, fsRightBndryData = None) 
    if st.checkbox('3.1 Upper Sediment Boundary'):
        st.subheader("Upper Sediment Boundary")
        session.isFSUpBndry = True
        dat_FSupbndry = st.file_uploader(
            "Upload Upper Sediment Boundary", type='txt')
        dat_FSupbndry_file = 'data/cache/FS_bientren.txt'
        if dat_FSupbndry is not None:
            with open(dat_FSupbndry_file, 'w') as writer:
                writer.write('%s' % (dat_FSupbndry.getvalue()))
        if os.path.exists(dat_FSupbndry_file):
            FSupbndry = parse_txt(dat_FSupbndry_file, filetype='boundary')
            print(FSupbndry.shape)
            session.fsUpBndryData = FSupbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSupbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSupbndry.shape[0]), y=FSupbndry),
                                      layout=dict(title="TSS[mg/l]"))
            st.plotly_chart(fig_FSupbndry)

    if st.checkbox('3.2 Bottom Sediment Boundary'):
        st.subheader("Bottom Sediment Boundary")
        session.isFSBotBndry = True
        dat_FSbotbndry = st.file_uploader(
            "Upload Bottom Sediment Boundary", type='txt')
        dat_FSbotbndry_file = 'data/cache/FS_bienduoi.txt'
        if dat_FSbotbndry is not None:
            with open(dat_FSbotbndry_file, 'w') as writer:
                writer.write('%s' % (dat_FSbotbndry.getvalue()))
        if os.path.exists(dat_FSbotbndry_file):
            FSbotbndry = parse_txt(dat_FSbotbndry_file, filetype='boundary')
            print(FSbotbndry.shape)
            session.fsBotBndryData = FSbotbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbotbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSbotbndry.shape[0]), y=FSbotbndry),
                                        layout=dict(title="TSS[mg/l"))
            st.plotly_chart(fig_FSbotbndry)

    if st.checkbox('3.3 Left Side Sediment Boundary'):
        st.subheader("Left Side Sediment Boundary")
        session.isFSLeftBndry = True
        dat_FSlbndry = st.file_uploader(
            "Upload Left Side Sediment Boundary", type='txt')
        dat_FSlbndry_file = 'data/cache/FS_bientrai.txt'
        if dat_FSlbndry is not None:
            with open(dat_FSlbndry_file, 'w') as writer:
                writer.write('%s' % (dat_FSlbndry.getvalue()))
        if os.path.exists(dat_FSlbndry_file):
            FSlbndry = parse_txt(dat_FSlbndry_file, filetype='boundary')
            print(FSlbndry.shape)
            session.fsLeftBndryData = FSlbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSlbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSlbndry.shape[0]), y=FSlbndry),
                                        layout=dict(title="TSS[mg/l]"))
            st.plotly_chart(fig_FSlbndry)

    if st.checkbox('3.4 Right Side Sediment Boundary'):
        st.subheader("Right Side Sediment Boundary")
        session.isFSRightBndry = True
        dat_FSrbndry = st.file_uploader(
            "Upload Right Side Sediment Boundary", type='txt')
        dat_FSrbndry_file = 'data/cache/FS_bienphai.txt'
        if dat_FSrbndry is not None:
            with open(dat_FSrbndry_file, 'w') as writer:
                writer.write('%s' % (dat_FSrbndry.getvalue()))
        if os.path.exists(dat_FSrbndry_file):
            FSrbndry = parse_txt(dat_FSrbndry_file, filetype='boundary')
            print(FSrbndry.shape)
            session.fsRightBndryData = FSrbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSrbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSrbndry.shape[0]), y=FSrbndry),
                                        layout=dict(title="TSS[mg/l]"))
            st.plotly_chart(fig_FSrbndry)