import os
import multiprocessing
import time
import streamlit as st
from multiprocessing import Pool

import pandas as pd
import numpy as np
import glob
from natsort import natsorted

import plotly
import plotly.offline
import plotly_express as px
import plotly.figure_factory as ff
import plotly.graph_objects as go

import SessionState as ss

def command_service():
    name = multiprocessing.current_process().name
    print(name, 'Starting')
    cmd = 'sh run_Sadec30m.sh'
    print(cmd)
    os.system(cmd)
    time.sleep(1)
    print(name, 'Exiting')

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
######################################################################
def parse_dat(file_name, verbose=True):
    if verbose: print(file_name)
    dat_str = np.genfromtxt(file_name, delimiter=' ')
    print(dat_str)
    dat = np.array(dat_str).reshape([-1, 5])
    dat = np.array(dat, dtype=np.float32)

    if verbose: print(dat.shape)
    return dat
######################################################################
def parse_grd(file_name, verbose=True):
    grd_str = np.genfromtxt(file_name, delimiter = ' ', dtype='unicode')
    if verbose: print(grd_str.shape)
    if verbose: print(grd_str[:5])
    grd = []
    for row in grd_str[5:]: # Parse from the line number 5th
        grd.append(np.float32(row.split()))
    grd = np.array(grd, dtype=np.float32)
    if verbose: print(grd.shape)
    return grd

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def write(session):
    # session = ss.get(
    #     isStart = False, magnitudeScalar = None,
    #     isProgress = False
    #     )
    # start_date = st.date_input("Start date", datetime.date(2020, 01, 01))
    # start_time = st.time_input('Start time', datetime.time(00, 00))
    # stop_date = st.date_input("Stop date", datetime.date(2020, 12, 31))
    # stop_time = st.time_input('Stop time', datetime.time(23, 59))
    # st.write('Start date:', start_date)
    # st.write('Stop date:', stop_date)
    # hours = st.slider('hour', 1, 1000, 500)
    # st.write('Simulated hours', hours)

    st.header('Setups')

    # try:
    #     hours = st.text_input('Add total number of simulation hours : ', 'Add a value')
    #     st.latex(r'''h''')
    #     if not hours.isnumeric():
    #         raise Exception('Your value is not number type !!! Please try again !')
    #     st.write('*The total number of simulation hours is *', hours, 'hours')
    # except:
    #     st.write('*Not a number !!! try again !!*')

    # try:
    #     sediment = st.text_input('Sediment starts from : ', 'Add a value')
    #     st.latex(r'''h''')
    #     if not sediment.isnumeric():
    #         raise Exception('Your value is not number type !!! Please try again !')
    #     st.write('*Sediment starts from *', sediment, 'hours')
    # except:
    #     st.write('*Not a number !!! try again !!*')

    # try:
    #     bedchange = st.text_input('Bedchange starts from : ', 'Add a value')
    #     st.latex(r'''h''')
    #     if not bedchange.isnumeric():
    #         raise Exception('Your value is not number type !!! Please try again !')
    #     st.write('*Bedchange starts from *', bedchange, 'hours')
    # except:
    #     st.write('*Not a number !!! try again !!*')
    """
    hours = st.slider('hour', 1, 1000, 10)
    st.write('Simulated hours', hours)

    sediment = st.slider('sediment', 1, 1000, 10)
    st.write('Sediment starts from', sediment)

    bedchange = st.slider('bedchange', 1, 1000, 10)
    st.write('Bedchange starts from', bedchange)
    """
    hours = st.text_input('Simulated hours : ', '500')
    if is_number(hours):
        st.write('*Total hours is *', hours, '*hrs*')
    else:
        st.write('*Not a number !!! try again !!*') 

    sediment = st.text_input('Sediment starts from: ', '10')
    if is_number(sediment):
        st.write('*Sediment starts from *', sediment, '*hr*')
    else:
        st.write('*Not a number !!! try again !!*') 

    bedchange = st.text_input('Bedchange starts from: ', '20')
    if is_number(bedchange):
        st.write('*Bedchange starts from *', bedchange, '*hr*')
    else:
        st.write('*Not a number !!! try again !!*') 

    #dimy = 981
    #dimx = 845
    #mag = -1*np.ones((dimy, dimx))

    dat_topo_file = 'data/cache/bandodosau.txt'
    if os.path.exists(dat_topo_file):
        map_topo = parse_txt(dat_topo_file, filetype='matrix')
        session.topoData = map_topo
        print(map_topo.shape)
        dimy, dimx = map_topo.shape
        mag = -1*np.ones((dimy, dimx))

            # st.image(mag)
            # st.image(mag)
    if st.checkbox('Run simulation'):
        fig = px.imshow(mag, color_continuous_scale='Blues')
        fig = st.plotly_chart(fig)

        # service = multiprocessing.Process(name='command_service', target=command_service)
        # service.start()
        
        status_text = st.empty()
        for hour in range(500):
            
            # time.sleep(0.05)
            vth_dir = 'core/Outputs/cache/velocity/VTH/'
            # z_dir = 'result/velocity/Z/'

            u_files = natsorted(glob.glob(os.path.join(vth_dir, 'u_*.npy')))
            v_files = natsorted(glob.glob(os.path.join(vth_dir, 'v_*.npy')))

            u = np.load(u_files[hour])
            v = np.load(v_files[hour])
            n, m = u.shape
            x, y = np.mgrid[0:n, 0:m]

            print(u.shape, v.shape)
            status_text.text("%i simulated hours complete %s, %s" % (hour, 
                u_files[hour].split('/')[-1], 
                v_files[hour].split('/')[-1],
                ))
            """
            vth_files = natsorted(glob.glob(os.path.join(vth_dir, '*.data')))
            # print(vth_files)
            # z_files = natsorted(glob.glob(os.path.join(z_dir, '*.grd')))

            vth_file = vth_files[hour]
            status_text.text("%i simulated hours complete, %s" % (hour, vth_file))
            # Read data from vth_file
            vth_dat = parse_dat(vth_file)
            # Take the magnitude
            mag = vth_dat[:,3]
            print(mag.shape)
            mag = mag.reshape(dimy, dimx)+hour
 
            fig = px.imshow(mag, color_continuous_scale='Blues')
            # fig.update_layout({"data": mag})
            # fig.Image = mag
            fig.plotly_chart(fig)
            # st.image(mag)
            """