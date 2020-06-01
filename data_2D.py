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
    # st.image("website/assets/logo.png", use_column_width=True)

    st.latex('1. Initial~Maps')
    ########################################################
    ###               INITIAL MAP                       ####
    ########################################################

    if st.checkbox('1.1 Topological Map'):
        st.subheader("Topological Map")

        option_topo = st.selectbox("Color scaler for Topography Map ", (
            'aggrnyl', 'agsunset', 'blackbody', 'bluered', 'blues', 'blugrn', 'bluyl', 'brwnyl',
            'bugn', 'bupu', 'burg', 'burgyl', 'cividis', 'darkmint', 'electric', 'emrld',
            'gnbu', 'greens', 'greys', 'hot', 'inferno', 'jet', 'magenta', 'magma',
            'mint',        'orrd',        'oranges',     'oryel',       'peach',       'pinkyl',      'plasma',      'plotly3',
            'pubu',        'pubugn',      'purd',        'purp',        'purples',     'purpor',      'rainbow',     'rdbu',
            'rdpu',        'redor',       'reds',        'sunset',      'sunsetdark',  'teal',        'tealgrn',     'viridis',
            'ylgn',        'ylgnbu',      'ylorbr',      'ylorrd',      'algae',       'amp',         'deep',        'dense',
            'gray',        'haline',      'ice',         'matter',      'solar',       'speed',       'tempo',       'thermal',
            'turbid',      'armyrose',    'brbg',        'earth',       'fall',        'geyser',      'prgn',        'piyg',
            'picnic',      'portland',    'puor',        'rdgy',        'rdylbu',      'rdylgn',      'spectral',    'tealrose',
            'temps',       'tropic',      'balance',     'curl',        'delta',       'edge',        'hsv',         'icefire',
            'phase',       'twilight',    'mrybm',       'mygbm'
        ))
        st.write('Your Scaler is :  ' + option_topo)

        dat_topo = st.file_uploader("Upload Topological Map", type="txt")
        if dat_topo:
            # Process you file here
            map_topo = parse_txt(dat_topo, filetype='matrix')
            print(map_topo.shape)
            fig_map_topo = px.imshow(np.transpose(map_topo),
                                     color_continuous_scale=option_topo,
                                     origin='lower',
                                     width=500)
            st.plotly_chart(fig_map_topo)

    if st.checkbox('1.2 Roughness Map'):
        st.subheader("Roughness Map")

        option_roughness = st.selectbox("Color scaler for Roughness Map ", (
            'aggrnyl', 'agsunset', 'blackbody', 'bluered', 'blues', 'blugrn', 'bluyl', 'brwnyl',
            'bugn', 'bupu', 'burg', 'burgyl', 'cividis', 'darkmint', 'electric', 'emrld',
            'gnbu', 'greens', 'greys', 'hot', 'inferno', 'jet', 'magenta', 'magma',
            'mint',        'orrd',        'oranges',     'oryel',       'peach',       'pinkyl',      'plasma',      'plotly3',
            'pubu',        'pubugn',      'purd',        'purp',        'purples',     'purpor',      'rainbow',     'rdbu',
            'rdpu',        'redor',       'reds',        'sunset',      'sunsetdark',  'teal',        'tealgrn',     'viridis',
            'ylgn',        'ylgnbu',      'ylorbr',      'ylorrd',      'algae',       'amp',         'deep',        'dense',
            'gray',        'haline',      'ice',         'matter',      'solar',       'speed',       'tempo',       'thermal',
            'turbid',      'armyrose',    'brbg',        'earth',       'fall',        'geyser',      'prgn',        'piyg',
            'picnic',      'portland',    'puor',        'rdgy',        'rdylbu',      'rdylgn',      'spectral',    'tealrose',
            'temps',       'tropic',      'balance',     'curl',        'delta',       'edge',        'hsv',         'icefire',
            'phase',       'twilight',    'mrybm',       'mygbm'
        ))
        st.write('Your Scaler is :  ' + option_roughness)

        dat_roughness = st.file_uploader("Upload Roughness Map", type="txt")
        if dat_roughness:
            # Process you file here
            map_roughness = parse_txt(dat_roughness, filetype='matrix')
            print(map_roughness.shape)
            fig_map_roughness = px.imshow(np.transpose(map_roughness),
                                          color_continuous_scale=option_roughness,
                                          origin='lower',
                                          width=500)
            st.plotly_chart(fig_map_roughness)

    if st.checkbox('1.3 Viscosity Map'):
        st.subheader('Viscosity Map')

        option_visco = st.selectbox("Color scaler for Viscosity Map ", (
            'aggrnyl', 'agsunset', 'blackbody', 'bluered', 'blues', 'blugrn', 'bluyl', 'brwnyl',
            'bugn', 'bupu', 'burg', 'burgyl', 'cividis', 'darkmint', 'electric', 'emrld',
            'gnbu', 'greens', 'greys', 'hot', 'inferno', 'jet', 'magenta', 'magma',
            'mint',        'orrd',        'oranges',     'oryel',       'peach',       'pinkyl',      'plasma',      'plotly3',
            'pubu',        'pubugn',      'purd',        'purp',        'purples',     'purpor',      'rainbow',     'rdbu',
            'rdpu',        'redor',       'reds',        'sunset',      'sunsetdark',  'teal',        'tealgrn',     'viridis',
            'ylgn',        'ylgnbu',      'ylorbr',      'ylorrd',      'algae',       'amp',         'deep',        'dense',
            'gray',        'haline',      'ice',         'matter',      'solar',       'speed',       'tempo',       'thermal',
            'turbid',      'armyrose',    'brbg',        'earth',       'fall',        'geyser',      'prgn',        'piyg',
            'picnic',      'portland',    'puor',        'rdgy',        'rdylbu',      'rdylgn',      'spectral',    'tealrose',
            'temps',       'tropic',      'balance',     'curl',        'delta',       'edge',        'hsv',         'icefire',
            'phase',       'twilight',    'mrybm',       'mygbm'
        ))
        st.write('Your Scaler is :  ' + option_visco)

        dat_viscosity = st.file_uploader("Upload Viscosity Map", type="txt")
        if dat_viscosity:
            map_viscosity = parse_txt(dat_viscosity, filetype='matrix')
            print(map_viscosity.shape)
            fig_map_viscosity = px.imshow(np.transpose(map_viscosity),
                                          color_continuous_scale=option_visco,
                                          origin='lower',
                                          width=500)
            st.plotly_chart(fig_map_viscosity)

    if st.checkbox('1.4 Fw Map'):
        st.subheader("Fw Map")

        option_fw = st.selectbox("Color scaler for Fw Map ", (
            'aggrnyl', 'agsunset', 'blackbody', 'bluered', 'blues', 'blugrn', 'bluyl', 'brwnyl',
            'bugn', 'bupu', 'burg', 'burgyl', 'cividis', 'darkmint', 'electric', 'emrld',
            'gnbu', 'greens', 'greys', 'hot', 'inferno', 'jet', 'magenta', 'magma',
            'mint',        'orrd',        'oranges',     'oryel',       'peach',       'pinkyl',      'plasma',      'plotly3',
            'pubu',        'pubugn',      'purd',        'purp',        'purples',     'purpor',      'rainbow',     'rdbu',
            'rdpu',        'redor',       'reds',        'sunset',      'sunsetdark',  'teal',        'tealgrn',     'viridis',
            'ylgn',        'ylgnbu',      'ylorbr',      'ylorrd',      'algae',       'amp',         'deep',        'dense',
            'gray',        'haline',      'ice',         'matter',      'solar',       'speed',       'tempo',       'thermal',
            'turbid',      'armyrose',    'brbg',        'earth',       'fall',        'geyser',      'prgn',        'piyg',
            'picnic',      'portland',    'puor',        'rdgy',        'rdylbu',      'rdylgn',      'spectral',    'tealrose',
            'temps',       'tropic',      'balance',     'curl',        'delta',       'edge',        'hsv',         'icefire',
            'phase',       'twilight',    'mrybm',       'mygbm'
        ))
        st.write('Your Scaler is :  ' + option_fw)

        dat_fw = st.file_uploader("Upload Fw Map", type='txt')
        if dat_fw:
            map_fw = parse_txt(dat_fw, filetype='matrix')
            print(map_fw.shape)
            fig_map_fw = px.imshow(np.transpose(map_fw),
                                   color_continuous_scale=option_fw,
                                   origin='lower',
                                   width=500)
            st.plotly_chart(fig_map_fw)

    ##################################################
    #   HYDROLOGY    BOUNDARIES                      #
    ##################################################

    st.latex('2. Boundaries')

    if st.checkbox('2.1 Upper Boundary'):
        st.subheader("Upper Boundary")
        dat_upbndry = st.file_uploader("Upload Upper Boundary", type='txt')
        if dat_upbndry:
            upbndry = parse_txt(dat_upbndry, filetype='boundary')
            print(upbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_up = st.selectbox("UP Boundary Type: ", ('Z', 'Q'))
            st.write(option_up)
            fig_upbndry = go.Figure(data=go.Scatter(
                x=np.arange(upbndry.shape[0]), y=upbndry))
            st.plotly_chart(fig_upbndry)

    if st.checkbox('2.2 Bottom Boundary'):
        st.subheader("Bottom Boundary")
        dat_botbndry = st.file_uploader("Upload Bottom Boundary", type='txt')
        if dat_botbndry:
            botbndry = parse_txt(dat_botbndry, filetype='boundary')
            print(botbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_bot = st.selectbox("BOT Boundary Type: ", ('Z', 'Q'))
            st.write(option_bot)
            fig_botbndry = go.Figure(data=go.Scatter(
                x=np.arange(botbndry.shape[0]), y=botbndry))
            st.plotly_chart(fig_botbndry)

    if st.checkbox('2.3 Left Side Boundary'):
        st.subheader("Left Side Boundary")
        dat_lbndry = st.file_uploader("Upload Left Side Boundary", type='txt')
        if dat_lbndry:
            lbndry = parse_txt(dat_lbndry, filetype='boundary')
            print(lbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_l = st.selectbox("LEFT Boundary Type: ", ('Z', 'Q'))
            st.write(option_l)
            fig_lbndry = go.Figure(data=go.Scatter(
                x=np.arange(lbndry.shape[0]), y=lbndry))
            st.plotly_chart(fig_lbndry)

    if st.checkbox('2.4 Right Side Boundary'):
        st.subheader("Right Side Boundary")
        dat_rbndry = st.file_uploader("Upload Right Side Boundary", type='txt')
        if dat_rbndry:
            rbndry = parse_txt(dat_rbndry, filetype='boundary')
            print(rbndry.shape)
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_r = st.selectbox("RIGHT Boundary Type: ", ('Z', 'Q'))
            st.write(option_r)
            fig_rbndry = go.Figure(data=go.Scatter(
                x=np.arange(rbndry.shape[0]), y=rbndry))
            st.plotly_chart(fig_rbndry)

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
