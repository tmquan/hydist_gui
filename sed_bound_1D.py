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

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

#def parse_1D(file):


def write(session):
    st.title("Data 1D")
    #############################################
    ####            Sediment Boundaries     #####
    #############################################
    # session = ss.get(
    #     isFSNo1Bndry = False, fsNo1BndryData = None,
    #     isFSNo2Bndry = False, fsNo2BndryData = None,
    #     isFSNo3Bndry = False, fsNo3BndryData = None,
    #     isFSNo4Bndry = False, fsNo4BndryData = None
    #     )
    st.latex('3.~Sediment~Boundaries')
    if st.checkbox('3.1 No.1 Sediment Boundary'):
        st.subheader("No.1 Sediment Boundary")
        session.isFSNo1Bndry = True
        dat_FSbndry1 = st.file_uploader(
            "Upload No.1 Sediment Boundary", type='txt')
        if dat_FSbndry1:
            FSbndry1 = parse_txt(dat_FSbndry1, filetype='boundary')
            print(FSbndry1.shape)
            session.fsNo1BndryData = FSbndry1
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry1 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry1.shape[0]), y=FSbndry1),
                                        layout=dict(title="TSS[mg/l]"))
            st.plotly_chart(fig_FSbndry1)

    if st.checkbox('3.2 No.2 Sediment Boundary'):
        st.subheader("No.2 Sediment Boundary")
        session.isFSNo2Bndry = True
        dat_FSbndry2 = st.file_uploader(
            "Upload No.2 Sedimnet Boundary", type='txt')
        if dat_FSbndry2:
            FSbndry2 = parse_txt(dat_FSbndry2, filetype='boundary')
            print(FSbndry2.shape)
            session.fsNo2BndryData = FSbndry2
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry2 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry2.shape[0]), y=FSbndry2),
                                        layout=dict(title="TSS[mg/l]"))
            st.plotly_chart(fig_FSbndry2)

    if st.checkbox('3.3 No.3 Sediment Boundary'):
        st.subheader("No.3 Sediment Boundary")
        session.isFSNo3Bndry = True
        dat_FSbndry3 = st.file_uploader(
            "Upload No.3 Sediment Boundary", type='txt')
        if dat_FSbndry3:
            FSbndry3 = parse_txt(dat_FSbndry3, filetype='boundary')
            print(FSbndry3.shape)
            session.fsNo3BndryData = FSbndry3
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry3 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry3.shape[0]), y=FSbndry3),
                                        layout=dict(title="TSS[mg/l]"))
            st.plotly_chart(fig_FSbndry3)

    if st.checkbox('3.4 No.4 Sediment Boundary'):
        st.subheader("No.4 Sedimnet Boundary")
        session.isFSNo4Bndry = True
        dat_FSbndry4 = st.file_uploader("Upload No.4 Boundary", type='txt')
        if dat_FSbndry4:
            FSbndry4 = parse_txt(dat_FSbndry4, filetype='boundary')
            print(FSbndry4.shape)
            session.fsNo4BndryData = FSbndry4
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry4 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry4.shape[0]), y=FSbndry4),
                                        layout=dict(title="TSS[mg/l]"))
            st.plotly_chart(fig_FSbndry4)