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
    st.title("Data 1D page")
    st.latex('1.~Initial~Maps')
    ########################################################
    ####            Maps                                ####
    ########################################################

    if st.checkbox('1.1 River Network Map'):
        st.subheader("River Network")
        dat_net = st.file_uploader("Upload River Network", type="txt")
        if dat_net:
            # Process you file here
            map_net = parse_txt(dat_net, filetype='matrix')
            print(map_net.shape)
            fig_map_net = px.imshow(np.transpose(map_net),
                                    color_continuous_scale='Blues',
                                    origin='lower',
                                    width=500)
            st.plotly_chart(fig_map_net)

    if st.checkbox('1.2 Cross Section Map'):
        st.subheader("Cross Section")
        dat_section = st.file_uploader("Upload Cross Section Map", type="txt")
        if dat_section:
            # Process you file here
            map_section = parse_txt(dat_section, filetype='matrix')
            print(map_section.shape)
            fig_map_section = px.imshow(np.transpose(map_section),
                                        color_continuous_scale='Purples_r',
                                        origin='lower',
                                        width=500)
            st.plotly_chart(fig_map_section)

    if st.checkbox('1.3 Bed Level Map'):
        st.subheader('Bed Level Map')
        dat_bed = st.file_uploader("Upload Bed level Map", type="txt")
        if dat_bed:
            map_bed = parse_txt(dat_bed, filetype='matrix')
            print(map_bed.shape)
            fig_map_bed = px.imshow(np.transpose(map_bed),
                                    color_continuous_scale='Blues',
                                    origin='lower',
                                    width=500)
            st.plotly_chart(fig_map_bed)

    if st.checkbox('1.4 Tributary Map'):
        st.subheader("Tributary Map")
        dat_tributary = st.file_uploader("Upload Tributary Map", type='txt')
        if dat_tributary:
            map_tributary = parse_txt(dat_tributary, filetype='matrix')
            print(map_tributary.shape)
            fig_map_tributary = px.imshow(np.transpose(map_tributary),
                                          color_continuous_scale='Blues',
                                          origin='lower',
                                          width=500)
            st.plotly_chart(fig_map_tributary)

    if st.checkbox('1.5 Tributary Connection Map'):
        st.subheader("Tributary Connection Map")
        dat_tributary_connect = st.file_uploader(
            "Upload Tributary Connection Map", type='txt')
        if dat_tributary_connect:
            map_tributary_connect = parse_txt(
                dat_tributary_connect, filetype='matrix')
            print(map_tributary_connect.shape)
            fig_map_tributary_connect = px.imshow(np.transpose(map_tributary_connect),
                                                  color_continuous_scale='Blues',
                                                  origin='lower',
                                                  width=500)
            st.plotly_chart(fig_map_tributary_connect)

    ########################################
    ###             Boundaries        ######
    ########################################
    st.latex('2.~Boundaries')

    if st.checkbox('2.1 No.1 Boundary'):
        st.subheader("No.1 Boundary")
        dat_bndry1 = st.file_uploader("Upload No.1 Boundary", type='txt')
        if dat_bndry1:
            bndry1 = parse_txt(dat_bndry1, filetype='boundary')
            print(bndry1.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_1 = st.selectbox("No.1 Boundary Type: ", ('Z', 'Q'))
            st.write(option_1)
            fig_bndry1 = go.Figure(data=go.Scatter(
                x=np.arange(bndry1.shape[0]), y=bndry1))
            st.plotly_chart(fig_bndry1)

    if st.checkbox('2.2 No.2 Boundary'):
        st.subheader("No.2 Boundary")
        dat_bndry2 = st.file_uploader("Upload No.2 Boundary", type='txt')
        if dat_bndry2:
            bndry2 = parse_txt(dat_bndry2, filetype='boundary')
            print(bndry2.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_2 = st.selectbox("No.2 Boundary Type: ", ('Z', 'Q'))
            st.write(option_2)
            fig_bndry2 = go.Figure(data=go.Scatter(
                x=np.arange(bndry2.shape[0]), y=bndry2))
            st.plotly_chart(fig_bndry2)

    if st.checkbox('2.3 No.3 Boundary'):
        st.subheader("No.3 Boundary")
        dat_bndry3 = st.file_uploader("Upload No.3 Boundary", type='txt')
        if dat_bndry3:
            bndry3 = parse_txt(dat_bndry3, filetype='boundary')
            print(bndry3.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_3 = st.selectbox("No.3 Boundary Type: ", ('Z', 'Q'))
            st.write(option_3)
            fig_bndry3 = go.Figure(data=go.Scatter(
                x=np.arange(bndry3.shape[0]), y=bndry3))
            st.plotly_chart(fig_bndry3)

    if st.checkbox('2.4 No.4 Boundary'):
        st.subheader("No.4 Boundary")
        dat_bndry4 = st.file_uploader("Upload No.4 Boundary", type='txt')
        if dat_bndry4:
            bndry4 = parse_txt(dat_bndry4, filetype='boundary')
            print(bndry4.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_4 = st.selectbox("No.4 Boundary Type: ", ('Z', 'Q'))
            st.write(option_4)
            fig_bndry4 = go.Figure(data=go.Scatter(
                x=np.arange(bndry4.shape[0]), y=bndry4))
            st.plotly_chart(fig_bndry4)

    #############################################
    ####            Sediment Boundaries     #####
    #############################################
    st.latex('3.~Sediment~Boundaries')

    if st.checkbox('3.1 No.1 Sediment Boundary'):
        st.subheader("No.1 Sediment Boundary")
        dat_FSbndry1 = st.file_uploader(
            "Upload No.1 Sediment Boundary", type='txt')
        if dat_FSbndry1:
            FSbndry1 = parse_txt(dat_FSbndry1, filetype='boundary')
            print(FSbndry1.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry1 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry1.shape[0]), y=FSbndry1))
            st.plotly_chart(fig_FSbndry1)

    if st.checkbox('3.2 No.2 Sediment Boundary'):
        st.subheader("No.2 Sediment Boundary")
        dat_FSbndry2 = st.file_uploader(
            "Upload No.2 Sedimnet Boundary", type='txt')
        if dat_FSbndry2:
            FSbndry2 = parse_txt(dat_FSbndry2, filetype='boundary')
            print(FSbndry2.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry2 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry2.shape[0]), y=FSbndry2))
            st.plotly_chart(fig_FSbndry2)

    if st.checkbox('3.3 No.3 Sediment Boundary'):
        st.subheader("No.3 Sediment Boundary")
        dat_FSbndry3 = st.file_uploader(
            "Upload No.3 Sediment Boundary", type='txt')
        if dat_FSbndry3:
            FSbndry3 = parse_txt(dat_FSbndry3, filetype='boundary')
            print(FSbndry3.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry3 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry3.shape[0]), y=FSbndry3))
            st.plotly_chart(fig_FSbndry3)

    if st.checkbox('3.4 No.4 Sediment Boundary'):
        st.subheader("No.4 Sedimnet Boundary")
        dat_FSbndry4 = st.file_uploader("Upload No.4 Boundary", type='txt')
        if dat_FSbndry4:
            FSbndry4 = parse_txt(dat_FSbndry4, filetype='boundary')
            print(FSbndry4.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            fig_FSbndry4 = go.Figure(data=go.Scatter(
                x=np.arange(FSbndry4.shape[0]), y=FSbndry4))
            st.plotly_chart(fig_FSbndry4)

    ################################################
    ####            Parameters                  ####
    ################################################
    st.latex('4. Parameters')

    try:
        water_level_1D = st.text_input('4.1 Water level : ', 'Add a value')
        st.latex(r'''m''')
        if not water_level_1D.isnumeric():
            raise Exception(
                'Your value is not number type !!! Please try again !')
        st.write('*The current Water level is *', water_level_1D, '*m*')
    except:
        st.write('*Not a number !!! try again !!*')

    try:
        discharge_1D = st.text_input('4.2 Discharge : ', 'Add a value')
        st.latex(r'''m^3/s''')
        if not discharge_1D.isnumeric():
            raise Exception(
                'Your value is not number type !!! Please try again !')
        st.write('*The current Discharge is *', discharge_1D, '*m3/s*')
    except:
        st.write('*Not a number !!! try again !!*')

    try:
        rough_coef_1D = st.text_input(
            '4.3 Roughness Coefficient : ', 'Add a value')
        if not rough_coef_1D.isnumeric():
            raise Exception(
                'Your value is not number type !!! Please try again !')
        st.write('*The current roughness coefficient is *', rough_coef_1D)
    except:
        st.write('*Not a number !!! try again !!*')

    try:
        dispersion_coef_1D = st.text_input(
            '4.4 Dispersion Coefficient  : ', 'Add a value')
        st.latex(r'''m^2/s''')
        if not dispersion_coef_1D.isnumeric():
            raise Exception(
                'Your value is not number type !!! Please try again !')
        st.write('*The current Dispersion Coefficient is *',
                 dispersion_coef_1D, '*m^2/s*')
    except:
        st.write('*Not a number !!! try again !!*')
