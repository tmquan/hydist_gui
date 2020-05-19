import plotly_express as px
import dash
import dash_html_components as html
import dash_core_components as dcc
from dash.dependencies import Input, Output
from dash.dependencies import Input, Output
import plotly.graph_objs as go
import time

import os
import numpy as np
data_dir = 'data/TanChau10m/'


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


map_topo = parse_txt(os.path.join(data_dir, 'bandodosau.txt'), filetype='matrix')
print(map_topo.shape)
fig_map_topo = px.imshow(np.transpose(map_topo),
                         color_continuous_scale='Blues',
                         origin='lower',
                         width=500)

map_roughness = parse_txt(os.path.join(data_dir, 'bandohsnham.txt'), filetype='matrix')
print(map_roughness.shape)
fig_map_roughness = px.imshow(np.transpose(map_roughness),
                         color_continuous_scale='Purples_r',
                         origin='lower',
                         width=500)

####
app = dash.Dash()
app.layout = html.Div([
    dcc.Tabs(id='tabs-example', value='tab-1', children=[
        dcc.Tab(label='Data', value='tab-1', children=[
            html.Label("Choose input data"),
            dcc.Dropdown(
                id='dropdown-1',
                options = [
                    {'label': 'Choose one', 'value': 'nan_map'},
                    {'label': 'Topological map', 'value': 'topo_map'},
                    {'label': 'Roughness map', 'value': 'roughness_map'},
                ],
            ),
            html.H1("Topological map"),
            dcc.Graph(figure=fig_map_topo, style={"width": "25%", "display": "inline-block"}),
            html.H1("Roughness map"),
            dcc.Graph(figure=fig_map_roughness, style={"width": "25%", "display": "inline-block"}),
        ]),
        dcc.Tab(label='Parameters', value='tab-2'),
        dcc.Tab(label='Run', value='tab-3'),
        dcc.Tab(label='Tools', value='tab-4'),

        dcc.Tab(label='Debug', value='tab-5', children=[
            html.Label("Choose input data"),
            dcc.Dropdown(
                id='demo-dropdown',
                options=[
                    {'label': 'New York City', 'value': 'NYC'},
                    {'label': 'Montreal', 'value': 'MTL'},
                    {'label': 'San Francisco', 'value': 'SF'}
                ],
                value='NYC'
            ),
            html.Div(id='dd-output-container'),

            dcc.Dropdown(
                id='dropdown-db',
                options = [
                    {'label': 'Choose one', 'value': 'nan_map'},
                    {'label': 'Topological map', 'value': 'topo_map'},
                    {'label': 'Roughness map', 'value': 'roughness_map'},
                ],
                value = 'topo_map'
            ),
            # html.H1("Topological map"),
            # dcc.Graph(figure=fig_map_topo, style={"width": "25%", "display": "inline-block"}),
            html.Div(id='dd-output-figure'),
            dcc.Graph(id='dd-figure', 
                # figure=go.Figure(), 
                style={"width": "25%", "display": "inline-block"}
                ),
        ]),
    ]),
])

@app.callback(
    dash.dependencies.Output('dd-output-figure', 'children'),
    [dash.dependencies.Input('dropdown-db', 'value')])
def update_output(value):
    return 'You have selected "{}"'.format(value)

@app.callback(
    dash.dependencies.Output('dd-figure', 'figure'),
    [dash.dependencies.Input('dropdown-db', 'value')])
def update_figure(value):
    if value=='topo_map':
        return fig_map_topo
    if value=='roughness_map':
        return fig_map_roughness



# Turn off reloader if inside Jupyter
app.run_server(use_reloader=True)
