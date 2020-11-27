import os
import streamlit as st
import numpy as np
import plotly_express as px
import plotly.graph_objects as go
import SessionState as ss
# not used as originally intended to be render on the page itself, but not able to do so.
# with open("website/assets/overall_100_topics_enhanced.html", 'r') as f:
#     html_string = f.read()


def parse_txt(filename, filetype='boundary'):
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
    # session = ss.get(
    #     isUpBndry = False, upBndryData = None,
    #     isBotBndry = False, botBndryData = None,
    #     isLeftBndry = False, leftBndryData = None,
    #     isRightBndry = False, rightBndryData = None)

    if st.checkbox('2.1 Upper Boundary'):
        st.subheader("Upper Boundary")
        session.isUpBndry = True
        dat_upbndry = st.file_uploader("Upload Upper Boundary", type='txt')
        dat_upbndry_file = 'data/cache/bientren.txt'
        if dat_upbndry is not None:
            with open(dat_upbndry_file, 'w') as writer:
                writer.write('%s' % (dat_upbndry.getvalue()))
        if os.path.exists(dat_upbndry_file):
            upbndry = parse_txt(dat_upbndry_file, filetype='boundary')
            print(upbndry.shape)
            session.upBndryData = upbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_up = st.selectbox("UP Boundary Type: ", ('Z', 'Q'))
            # st.write(option_up)
            
            if option_up == "Z":
                fig_upbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(upbndry.shape[0]), y=upbndry), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_upbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(upbndry.shape[0]), y=upbndry), 
                                        layout=dict(title="Q[m^3/s]"))
                                                    # x="hours[h]", y="Q[m^3/s]"))
            st.plotly_chart(fig_upbndry)

    if st.checkbox('2.2 Bottom Boundary'):
        st.subheader("Bottom Boundary")
        session.isBotBndry = True
        dat_botbndry = st.file_uploader("Upload Bottom Boundary", type='txt')
        dat_botbndry_file = 'data/cache/bienduoi.txt'
        if dat_botbndry is not None:
            with open(dat_botbndry_file, 'w') as writer:
                writer.write('%s' % (dat_botbndry.getvalue()))
        if os.path.exists(dat_botbndry_file):
            botbndry = parse_txt(dat_botbndry_file, filetype='boundary')
            print(botbndry.shape)
            session.botBndryData = botbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_bot = st.selectbox("BOT Boundary Type: ", ('Z', 'Q'))
            # st.write(option_bot)
            if option_bot == "Z":
                fig_botbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(botbndry.shape[0]), y=botbndry), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_botbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(botbndry.shape[0]), y=botbndry), 
                                        layout=dict(title="Q[m^3/s]"))
            # fig_botbndry = go.Figure(data=go.Scatter(
            #     x=np.arange(botbndry.shape[0]), y=botbndry))
            st.plotly_chart(fig_botbndry)

    if st.checkbox('2.3 Left Side Boundary'):
        st.subheader("Left Side Boundary")
        session.isLeftBndry = True
        dat_lbndry = st.file_uploader("Upload Left Side Boundary", type='txt')
        dat_lbndry_file = 'data/cache/bientrai.txt'
        if dat_lbndry is not None:
            with open(dat_lbndry_file, 'w') as writer:
                writer.write('%s' % (dat_lbndry.getvalue()))
        if os.path.exists(dat_lbndry_file):
            lbndry = parse_txt(dat_lbndry_file, filetype='boundary')
            print(lbndry.shape)
            session.leftBndryData = lbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_l = st.selectbox("LEFT Boundary Type: ", ('Z', 'Q'))
            # st.write(option_l)
            if option_l == "Z":
                fig_lbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(lbndry.shape[0]), y=lbndry), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_lbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(lbndry.shape[0]), y=lbndry), 
                                        layout=dict(title="Q[m^3/s]"))
            # fig_lbndry = go.Figure(data=go.Scatter(
            #     x=np.arange(lbndry.shape[0]), y=lbndry))
            st.plotly_chart(fig_lbndry)

    if st.checkbox('2.4 Right Side Boundary'):
        st.subheader("Right Side Boundary")
        session.isRightBndry = True
        dat_rbndry = st.file_uploader("Upload Right Side Boundary", type='txt')
        dat_rbndry_file = 'data/cache/bienphai.txt'
        if dat_rbndry is not None:
            with open(dat_rbndry_file, 'w') as writer:
                writer.write('%s' % (dat_rbndry.getvalue()))
        if os.path.exists(dat_rbndry_file):
            rbndry = parse_txt(dat_rbndry_file, filetype='boundary')
            print(rbndry.shape)
            session.rightBndryData = rbndry
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_r = st.selectbox("RIGHT Boundary Type: ", ('Z', 'Q'))
            # st.write(option_r)
            if option_r == "Z":
                fig_rbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(rbndry.shape[0]), y=rbndry), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_rbndry = go.Figure(data=go.Scatter(
                                            x=np.arange(rbndry.shape[0]), y=rbndry), 
                                        layout=dict(title="Q[m^3/s]"))
            # fig_rbndry = go.Figure(data=go.Scatter(
                # x=np.arange(rbndry.shape[0]), y=rbndry))
            st.plotly_chart(fig_rbndry)