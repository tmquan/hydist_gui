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
    cmd = 'sh run_TanChau20m.sh'
    print(cmd)
    os.system(cmd)
    time.sleep(1)
    print(name, 'Exiting')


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

    hours = st.slider('hour', 1, 1000, 10)
    st.write('Simulated hours', hours)

    sediment = st.slider('sediment', 1, 1000, 10)
    st.write('Sediment starts from', sediment)

    bedchange = st.slider('bedchange', 1, 1000, 10)
    st.write('Bedchange starts from', bedchange)

    dimy = 981
    dimx = 845
    mag = -1*np.ones((dimy, dimx))

    

    if st.button('Start'):
        session.isStart = True
        option_mag = st.selectbox("Color scaler for magnitude ", (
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
        st.write('Your Scaler is :  ' + option_mag)
        session.magnitudeScalar = option_mag
        fig_mag = px.imshow(mag, 
                            color_continuous_scale=option_mag,
                            # color_continuous_midpoint=0.5,
                            range_color=(0, 1),
                            origin='lower',
                            width=435)
        fig_fix = st.plotly_chart(fig_mag)

        # service = multiprocessing.Process(name='command_service', target=command_service)
        # service.start()
        if st.button("Run"):
        # if st.checkbox('Progress'):
            session.isProgress = True
            status_text = st.empty()
            service = multiprocessing.Process(name='command_service', target=command_service)
            service.start()
            if st.button("Stop"):
                service.terminate()
            for hour in range(hours):
                # # status_text.text("%i simulated hours complete" % hour)
                # # time.sleep(0.05)
                # vth_dir = 'core/Outputs/TanChau10m/velocity/VTH/'
                # # z_dir = 'result/velocity/Z/'

                # vth_files = natsorted(glob.glob(os.path.join(vth_dir, '*.data')))
                # # print(vth_files)
                # # z_files = natsorted(glob.glob(os.path.join(z_dir, '*.grd')))

                # vth_file = vth_files[hour]
                # status_text.text("%i simulated hours complete, %s" % (hour, vth_file))
                # # Read data from vth_file
                # vth_dat = parse_dat(vth_file)
                # # Take the magnitude
                # mag = vth_dat[:,3]
                # print(mag.shape)
                # mag = mag.reshape(dimy, dimx)+hour
                vth_dir = 'core/Outputs/TanChau20m/velocity/VTH/'
                u_files = natsorted(glob.glob(os.path.join(vth_dir, 'u*')))
                v_files = natsorted(glob.glob(os.path.join(vth_dir, 'v*')))
                z_files = natsorted(glob.glob(os.path.join(vth_dir, 'z*')))

                u_file = u_files[hour]
                v_file = v_files[hour]
                z_file = z_files[hour]
                u = np.load(u_file).transpose()
                v = np.load(v_file).transpose()
                y, x = np.meshgrid(np.arange(0, dimy, 1), np.arange(0, dimx, 1))
                time.sleep(2)
                mag = np.sqrt(u**2+v**2)
                fig_mag = px.imshow(mag, 
                                color_continuous_scale=option_mag,
                                # color_continuous_midpoint=0.5,
                                range_color=(0, 1),
                                origin='lower',
                                width=435)
                fig_fix.plotly_chart(fig_mag)

                # fig_vth = ff.create_quiver(x, y, u, v,
                #            scale=.25,
                #            arrow_scale=.4,
                #            name='quiver',
                #            line_width=1)

                # fig_vth.plotly_chart(fig_vth)
                print(u.shape, v.shape, x.shape, y.shape)
                status_text.text("%i simulated hours complete, \n%s \n%s \n%s" % (hour, u_file, v_file, z_file))