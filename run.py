import os
import multiprocessing # Run and display at the same time
import subprocess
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
import psutil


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
    hours = st.text_input('Simulated hours : ', '10')
    if is_number(hours):
        st.write('*Total hours is *', hours, '*hrs*')
    else:
        st.write('*Not a number !!! try again !!*') 

    sediment = st.text_input('Sediment starts from: ', '1')
    if is_number(sediment):
        st.write('*Sediment starts from *', sediment, '*hr*')
    else:
        st.write('*Not a number !!! try again !!*') 

    bedchange = st.text_input('Bedchange starts from: ', '2')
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
        # print(map_topo.shape)
        dimy, dimx = map_topo.shape
        mag = -1*np.ones((dimy, dimx))


    if st.checkbox('Run simulation'):
        st.sidebar.title("Controls")
        run_1 = st.sidebar.button("Start Run")
        run_2 = st.sidebar.button("Stop Run")
        vis_1 = st.sidebar.button("Start Display")
        vis_2 = st.sidebar.button("Stop Display")

        state = ss.get(pid=None)

        status_txt = st.empty()

        home_folder = os.getenv("HOME")
        work_folder = os.path.join(home_folder, 'hydist_gui')
        core_folder = os.path.join(work_folder, 'core')
        outs_folder = os.path.join(core_folder, 'Outputs/cache')

        cmd_txt = st.empty()
       
        cmd_str = "python rep.py --hour=%d --sediment=%d --bed_change=%d --pickup_dirs=%s" \
                      % (int(hours), 
                         int(sediment), 
                         int(bedchange), 
                         "Inputs/cache"
                         )
        def run():
            
            
            # cmd_txt.text(cmd_str)
            # output = subprocess.check_output(cmd_str, shell=True, stderr=subprocess.STDOUT)
            print(cmd_str)
            # os.system(cmd_str)
            # status_txt.text(output)
            # output = subprocess.check_output('ls', shell=True)
            # print(output)
            # output = os.system('ls')
            # st.write(output)
            

        if run_1:
            assert 'core' in core_folder
            os.chdir(core_folder)
            # os.system("rm -rfv %s" %(outs_folder))

            p = multiprocessing.Process(target=run)
            p.start()
            state.pid = p.pid
            # st.write("Started process run with pid:", state.pid)
            status_txt.text("Started process run with pid: %d" % state.pid)
            cmd_txt.text(cmd_str)
            
        if run_2:
            # status_txt.text("Stopped Running")
            p = psutil.Process(state.pid)
            p.terminate()
            # st.write("Stopped process run with pid:", state.pid)
            status_txt.text("Stopped process run with pid: %d" % state.pid)
            state.pid = None

            os.chdir(work_folder)

