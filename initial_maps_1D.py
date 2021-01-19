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
    # session = ss.get(
    #     isRiverNetworkMap = False, riverNetworkMap = None,
    #     isCrossSectionMap = False, crossSectionMap = None,
    #     isBedLevelMap = False, bedLevelMap = None,
    #     isTributaryMap = False, tributaryMap = None,
    #     isTributaryConnectionMap = False, tributaryConnectionMap = None)
    st.latex('1.~Initial~Maps')
    ########################################################
    ####            Maps                                ####
    ########################################################

    if st.checkbox('1.1 River Network Map'):
        st.subheader("River Network")
        session.isRiverNetworkMap = True
        dat_net = st.file_uploader("Upload River Network", type="txt")
        session.riverNetworkMap = dat_net
        # if dat_net:
        #     # Process you file here
        #     map_net = parse_txt(dat_net, filetype='matrix')
        #     print(map_net.shape)
        #     fig_map_net = px.imshow(np.transpose(map_net),
        #                              color_continuous_scale='Blues',
        #                              origin='lower',
        #                              width=500)
        #     st.plotly_chart(fig_map_net)

    if st.checkbox('1.2 Cross Section Map'):
        st.subheader("Cross Section")
        session.isCrossSectionMap = True
        dat_section = st.file_uploader("Upload Cross Section Map", type="txt")
        session.crossSectionMap = dat_section
        # if dat_section:
        #     # Process you file here
        #     map_section = parse_txt(dat_section, filetype='matrix')
        #     print(map_section.shape)
        #     fig_map_section = px.imshow(np.transpose(map_section),
        #                              color_continuous_scale='Purples_r',
        #                              origin='lower',
        #                              width=500)
        #     st.plotly_chart(fig_map_section)

    if st.checkbox('1.3 Bed Level Map'):
        st.subheader('Bed Level Map')
        session.isBedLevelMap = True
        dat_bed = st.file_uploader("Upload Bed level Map", type="txt")
        if dat_bed:
            map_bed = parse_txt(dat_bed, filetype='matrix')
            print(map_bed.shape)
            session.bedLevelMap = map_bed
            #fig_map_bed = go.Figure(data=go.Scatter(x=np.arange(dat_bed.shape[3]), y=dat_bed[4,:]]))
            # st.plotly_chart(fig_map_bed)

    if st.checkbox('1.4 Tributary Map'):
        st.subheader("Tributary Map")
        session.isTributaryMap = True
        dat_tributary = st.file_uploader("Upload Tributary Map", type='txt')
        session.tributaryMap = dat_tributary
        # if dat_tributary:
        #     map_tributary = parse_txt(dat_tributary, filetype='matrix')
        #     print(map_tributary.shape)
        #     fig_map_tributary = px.imshow(np.transpose(map_tributary),
        #                             color_continuous_scale='Blues',
        #                            origin='lower',
        #                             width=500)
        #     st.plotly_chart(fig_map_tributary)

    if st.checkbox('1.5 Tributary Connection Map'):
        st.subheader("Tributary Connection Map")
        session.isTributaryConnectionMap = True
        dat_tributary_connect = st.file_uploader("Upload Tributary Connection Map", type='txt')
        session.tributaryConnectionMap = dat_tributary_connect
        # if dat_tributary_connect:
        #     map_tributary_connect = parse_txt(dat_tributary_connect, filetype='matrix')
        #     print(map_tributary_connect.shape)
        #     fig_map_tributary_connect = px.imshow(np.transpose(map_tributary_connect),
        #                             color_continuous_scale='Blues',
        #                            origin='lower',
        #                             width=500)
        #     st.plotly_chart(fig_map_tributary_connect)
