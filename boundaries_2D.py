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
    ##################################################
    #   HYDROLOGY    BOUNDARIES                      #
    ##################################################
    st.latex('2.~Boundaries')
    session = ss.get(
        isUpBndry = False, upBndryData = None,
        isBotBndry = False, botBndryData = None,
        isLeftBndry = False, leftBndryData = None,
        isRightBndry = False, rightBndryData = None)

    if st.checkbox('2.1 Upper Boundary'):
        st.subheader("Upper Boundary")
        session.isUpBndry = True
        dat_upbndry = st.file_uploader("Upload Upper Boundary", type='txt')
        if dat_upbndry:
            upbndry = parse_txt(dat_upbndry, filetype='boundary')
            print(upbndry.shape)
            session.upBndryData = upbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_up = st.selectbox("UP Boundary Type: ", ('Z', 'Q'))
            st.write(option_up)
            fig_upbndry = go.Figure(data=go.Scatter(
                x=np.arange(upbndry.shape[0]), y=upbndry))
            st.plotly_chart(fig_upbndry)

    if st.checkbox('2.2 Bottom Boundary'):
        st.subheader("Bottom Boundary")
        session.isBotBndry = True
        dat_botbndry = st.file_uploader("Upload Bottom Boundary", type='txt')
        if dat_botbndry:
            botbndry = parse_txt(dat_botbndry, filetype='boundary')
            print(botbndry.shape)
            session.botBndryData = botbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_bot = st.selectbox("BOT Boundary Type: ", ('Z', 'Q'))
            st.write(option_bot)
            fig_botbndry = go.Figure(data=go.Scatter(
                x=np.arange(botbndry.shape[0]), y=botbndry))
            st.plotly_chart(fig_botbndry)

    if st.checkbox('2.3 Left Side Boundary'):
        st.subheader("Left Side Boundary")
        session.isLeftBndry = True
        dat_lbndry = st.file_uploader("Upload Left Side Boundary", type='txt')
        if dat_lbndry:
            lbndry = parse_txt(dat_lbndry, filetype='boundary')
            print(lbndry.shape)
            session.leftBndryData = lbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_l = st.selectbox("LEFT Boundary Type: ", ('Z', 'Q'))
            st.write(option_l)
            fig_lbndry = go.Figure(data=go.Scatter(
                x=np.arange(lbndry.shape[0]), y=lbndry))
            st.plotly_chart(fig_lbndry)

    if st.checkbox('2.4 Right Side Boundary'):
        st.subheader("Right Side Boundary")
        session.isRightBndry = True
        dat_rbndry = st.file_uploader("Upload Right Side Boundary", type='txt')
        if dat_rbndry:
            rbndry = parse_txt(dat_rbndry, filetype='boundary')
            print(rbndry.shape)
            session.rightBndryData = rbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_r = st.selectbox("RIGHT Boundary Type: ", ('Z', 'Q'))
            st.write(option_r)
            fig_rbndry = go.Figure(data=go.Scatter(
                x=np.arange(rbndry.shape[0]), y=rbndry))
            st.plotly_chart(fig_rbndry)