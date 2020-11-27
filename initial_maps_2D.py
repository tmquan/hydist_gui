import os
from cStringIO import StringIO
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

# @st.cache(suppress_st_warning=True)
# def draw_matrix_map(data, session, attr_name, option):
#     dataMap = parse_txt(data)
#     session.attr_name = dataMap
#     print(dataMap.shape)
#     figDataMap = px.imshow(np.transpose(dataMap),
#                                      color_continuous_scale=option,
#                                      origin='lower',
#                                      width=500)
#     st.plotly_chart(figDataMap)


def write(session):
    st.title("Data 2D page")
    # st.image("website/assets/logo.png", use_column_width=True)
    # session = ss.get(
    #     isTopoMap = False, topoScalar = None, topoData = None,
    #     isRoughMap = False, roughScalar = None, roughData = None,
    #     isViscoMap = False, viscoScalar = None, viscoData = None,
    #     isFwMap = False, fwScalar = None, fwData = None
    #     )
    st.latex('1.~Initial~Maps')
    ########################################################
    ###               INITIAL MAP                       ####
    ########################################################

    if st.checkbox('1.1 Topological Map'):
        st.subheader("Topological Map")
        session.isTopoMap = True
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
        session.topoScalar = option_topo
        dat_topo = st.file_uploader("Upload Topological Map", type="txt")
        dat_topo_file = 'data/cache/bandodosau.txt'
        if dat_topo is not None:
            with open(dat_topo_file, 'w') as writer:
                writer.write('%s' % (dat_topo.getvalue()))
        if os.path.exists(dat_topo_file):
            map_topo = parse_txt(dat_topo_file, filetype='matrix')
            session.topoData = map_topo
            print(map_topo.shape)
            fig_map_topo = px.imshow(np.transpose(map_topo),
                                     labels=dict(color=" [m]"),
                                     color_continuous_scale=option_topo,
                                     origin='lower',
                                     width=500)
            st.plotly_chart(fig_map_topo)
            # draw_matrix_map(data_topo, session, "topoData", option_topo)

    if st.checkbox('1.2 Roughness Map'):
        st.subheader("Roughness Map")
        session.isRoughMap = True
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
        session.roughScalar = option_roughness
        dat_roughness = st.file_uploader("Upload Roughness Map", type="txt")
        dat_roughness_file = 'data/cache/bandohsnham.txt'
        if dat_roughness is not None:
            with open(dat_roughness_file, 'w') as writer:
                writer.write('%s' % (dat_roughness.getvalue()))
        if os.path.exists(dat_roughness_file):
            map_roughness = parse_txt(dat_roughness_file, filetype='matrix')
            session.roughData = map_roughness
            print(map_roughness.shape)
            fig_map_roughness = px.imshow(np.transpose(map_roughness),
                                          # labels=dict(color=" (m)"),
                                          color_continuous_scale=option_roughness,
                                          origin='lower',
                                          width=500)
            st.plotly_chart(fig_map_roughness)

    if st.checkbox('1.3 Viscosity Map'):
        st.subheader('Viscosity Map')
        session.isViscoMap = True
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
        session.viscoScalar = option_visco
        dat_viscosity = st.file_uploader("Upload Viscosity Map", type="txt")
        dat_viscosity_file = 'data/cache/bandohsnhotroiA.txt'
        if dat_viscosity is not None:
            with open(dat_viscosity_file, 'w') as writer:
                writer.write('%s' % (dat_viscosity.getvalue()))
        if os.path.exists(dat_viscosity_file):
            map_viscosity = parse_txt(dat_viscosity_file, filetype='matrix')
            print(map_viscosity.shape)
            session.viscoData = map_viscosity
            fig_map_viscosity = px.imshow(np.transpose(map_viscosity),
                                          labels=dict(color="[m^2/s]"),
                                          color_continuous_scale=option_visco,
                                          origin='lower',
                                          width=500)
            st.plotly_chart(fig_map_viscosity)

    if st.checkbox('1.4 Fw Map'):
        st.subheader("Fw Map")  
        session.isFwMap = True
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
        session.fwScalar = option_fw
        dat_fw = st.file_uploader("Upload Fw Map", type='txt')
        dat_fw_file = 'data/cache/bandoFw.txt'
        if dat_fw is not None:
            with open(dat_fw_file, 'w') as writer:
                writer.write('%s' % (dat_fw.getvalue()))
        if os.path.exists(dat_fw_file):
            map_fw = parse_txt(dat_fw_file, filetype='matrix')
            print(map_fw.shape)
            session.fwData = map_fw
            fig_map_fw = px.imshow(np.transpose(map_fw),
                                   color_continuous_scale=option_fw,
                                   origin='lower',
                                   width=500)
            st.plotly_chart(fig_map_fw)