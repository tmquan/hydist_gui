import streamlit as st
import numpy as np
import plotly_express as px
import plotly.graph_objects as go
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


def write():
    st.title("Data 2D page")
    ########################################################
    ###        SEDIMENT CONCENTRATION                    ###
    ########################################################
    st.latex('3. Sediment~Boundaries')
    if st.checkbox('3.1 Upper Sediment Boundary'):
        st.subheader("Upper Sediment Boundary")
        dat_FSupbndry = st.file_uploader(
            "Upload Upper Sediment Boundary", type='txt')
        if dat_FSupbndry:
            FSupbndry = parse_txt(dat_FSupbndry, filetype='boundary')
            print(FSupbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSupbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSupbndry.shape[0]), y=FSupbndry))
            st.plotly_chart(fig_FSupbndry)

    if st.checkbox('3.2 Bottom Sediment Boundary'):
        st.subheader("Bottom Sediment Boundary")
        dat_FSbotbndry = st.file_uploader(
            "Upload Bottom Sediment Boundary", type='txt')
        if dat_FSbotbndry:
            FSbotbndry = parse_txt(dat_FSbotbndry, filetype='boundary')
            print(FSbotbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbotbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSbotbndry.shape[0]), y=FSbotbndry))
            st.plotly_chart(fig_FSbotbndry)

    if st.checkbox('3.3 Left Side Sediment Boundary'):
        st.subheader("Left Side Sediment Boundary")
        dat_FSlbndry = st.file_uploader(
            "Upload Left Side Sediment Boundary", type='txt')
        if dat_FSlbndry:
            FSlbndry = parse_txt(dat_FSlbndry, filetype='boundary')
            print(FSlbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSlbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSlbndry.shape[0]), y=FSlbndry))
            st.plotly_chart(fig_FSlbndry)

    if st.checkbox('3.4 Right Side Sediment Boundary'):
        st.subheader("Right Side Sediment Boundary")
        dat_FSrbndry = st.file_uploader(
            "Upload Right Side Sediment Boundary", type='txt')
        if dat_FSrbndry:
            FSrbndry = parse_txt(dat_FSrbndry, filetype='boundary')
            print(FSrbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSrbndry = go.Figure(data=go.Scatter(
                x=np.arange(FSrbndry.shape[0]), y=FSrbndry))
            st.plotly_chart(fig_FSrbndry)
