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
    st.title("Data 1D page")
    ########################################
    ###             Boundaries        ######
    ########################################
    st.latex('2.~Boundaries')
    # session = ss.get(
    #     isNo1Bndry = False, no1BndryData = None,
    #     isNo2Bndry = False, no2BndryData = None,
    #     isNo3Bndry = False, no3BndryData = None,
    #     isNo4Bndry = False, no4BndryData = None)
    if st.checkbox('2.1 No.1 Boundary'):
        st.subheader("No.1 Boundary")
        session.isNo1Bndry = True
        dat_bndry1 = st.file_uploader("Upload No.1 Boundary", type='txt')
        if dat_bndry1:
            bndry1 = parse_txt(dat_bndry1, filetype='boundary')
            print(bndry1.shape)
            session.no1BndryData = bndry1
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_1 = st.selectbox("No.1 Boundary Type: ", ('Z', 'Q'))
            # st.write(option_1)
            if option_1 == "Z":
                fig_bndry1 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry1.shape[0]), y=bndry1), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_bndry1 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry1.shape[0]), y=bndry1), 
                                        layout=dict(title="Q[m^3/s]"))
            # fig_bndry1 = go.Figure(data=go.Scatter(
            #     x=np.arange(bndry1.shape[0]), y=bndry1))
            st.plotly_chart(fig_bndry1)

    if st.checkbox('2.2 No.2 Boundary'):
        st.subheader("No.2 Boundary")
        session.isNo2Bndry = True
        dat_bndry2 = st.file_uploader("Upload No.2 Boundary", type='txt')
        if dat_bndry2:
            bndry2 = parse_txt(dat_bndry2, filetype='boundary')
            print(bndry2.shape)
            session.no2BndryData = bndry2
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_2 = st.selectbox("No.2 Boundary Type: ", ('Z', 'Q'))
            # st.write(option_2)
            if option_2 == "Z":
                fig_bndry2 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry2.shape[0]), y=bndry2), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_bndry2 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry2.shape[0]), y=bndry2), 
                                        layout=dict(title="Q[m^3/s]"))
            # fig_bndry2 = go.Figure(data=go.Scatter(
                # x=np.arange(bndry2.shape[0]), y=bndry2))
            st.plotly_chart(fig_bndry2)

    if st.checkbox('2.3 No.3 Boundary'):
        st.subheader("No.3 Boundary")
        session.isNo3Bndry = True
        dat_bndry3 = st.file_uploader("Upload No.3 Boundary", type='txt')
        if dat_bndry3:
            bndry3 = parse_txt(dat_bndry3, filetype='boundary')
            print(bndry3.shape)
            session.no3BndryData = bndry3
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_3 = st.selectbox("No.3 Boundary Type: ", ('Z', 'Q'))
            # st.write(option_3)
            if option_up == "Z":
                fig_bndry3 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry3.shape[0]), y=bndry3), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_bndry3 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry3.shape[0]), y=bndry3), 
                                        layout=dict(title="Q[m^3/s]"))
            # fig_bndry3 = go.Figure(data=go.Scatter(
                # x=np.arange(bndry3.shape[0]), y=bndry3))
            st.plotly_chart(fig_bndry3)

    if st.checkbox('2.4 No.4 Boundary'):
        st.subheader("No.4 Boundary")
        session.isNo4Bndry = True
        dat_bndry4 = st.file_uploader("Upload No.4 Boundary", type='txt')
        if dat_bndry4:
            bndry4 = parse_txt(dat_bndry4, filetype='boundary')
            print(bndry4.shape)
            session.no4BndryData = bndry4
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_4 = st.selectbox("No.4 Boundary Type: ", ('Z', 'Q'))
            # st.write(option_4)
            if option_up == "Z":
                fig_bndry4 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry4.shape[0]), y=bndry4), 
                                        layout=dict(title="Z[m]"))
            else:
                fig_bndry4 = go.Figure(data=go.Scatter(
                                            x=np.arange(bndry4.shape[0]), y=bndry4), 
                                        layout=dict(title="Q[m^3/s]"))
            # fig_bndry4 = go.Figure(data=go.Scatter(
                # x=np.arange(bndry4.shape[0]), y=bndry4))
            st.plotly_chart(fig_bndry4)