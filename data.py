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
    st.title("Data page")
    # st.image("website/assets/logo.png", use_column_width=True)

    if st.checkbox('Topological Map'):
        st.subheader("Topological Map")
        dat_topo = st.file_uploader("Upload Topological Map", type="txt")
        if dat_topo:
            # Process you file here
            map_topo = parse_txt(dat_topo, filetype='matrix')
            print(map_topo.shape)
            fig_map_topo = px.imshow(np.transpose(map_topo),
                                     color_continuous_scale='Blues',
                                     origin='lower',
                                     width=500)
            st.plotly_chart(fig_map_topo)



    if st.checkbox('Roughness Map'):
        st.subheader("Roughness Map")
        dat_roughness = st.file_uploader("Upload Roughness Map", type="txt")
        if dat_roughness:
            # Process you file here
            map_roughness = parse_txt(dat_roughness, filetype='matrix')
            print(map_roughness.shape)
            fig_map_roughness = px.imshow(np.transpose(map_roughness),
                                     color_continuous_scale='Purples_r',
                                     origin='lower',
                                     width=500)
            st.plotly_chart(fig_map_roughness)

    if st.checkbox('Viscosity Map'):
        st.subheader('Viscosity Map')
        dat_viscosity = st.file_uploader("Upload Viscosity Map",type="txt")
        if dat_viscosity:
            map_viscosity = parse_txt(dat_viscosity,filetype='matrix')
            print(map_viscosity.shape)
            fig_map_viscosity = px.imshow(np.transpose(map_viscosity),
                                    color_continuous_scale='Blues',
                                    origin='lower',
                                    width=500)
            st.plotly_chart(fig_map_viscosity)

    if st.checkbox('Fw Map'):
        st.subheader("Fw Map")
        dat_fw = st.file_uploader("Upload Fw Map",type='txt')
        if dat_fw:
            map_fw = parse_txt(dat_fw, filetype='matrix')
            print(map_fw.shape)
            fig_map_fw = px.imshow(np.transpose(map_fw),
                                    color_continuous_scale='Blues',
                                   origin='lower',
                                    width=500)
            st.plotly_chart(fig_map_fw)

    if st.checkbox('Upper Boundary'):
        st.subheader("Upper Boundary")
        dat_upbndry = st.file_uploader("Upload Upper Boundary",type='txt')
        if dat_upbndry:
            upbndry = parse_txt(dat_upbndry,filetype='boundary') 
            print(  upbndry.shape )
            # if st.selectbox("Boundary Type: ",('Z','Q')):
            option_up = st.selectbox("Boundary Type: ",('Z','Q'))
            st.write(option_up)
            fig_upbndry=go.Figure(data=go.Scatter(x=np.arange(upbndry.shape[0]),y=upbndry))
            st.plotly_chart(fig_upbndry)
        
        