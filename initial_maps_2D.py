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
    st.latex('1.~Initial~Maps')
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
