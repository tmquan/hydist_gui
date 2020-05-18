import dash
import dash_html_components as html
import dash_core_components as dcc

from dash.dependencies import Input, Output

external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

app.layout = html.Div([
    dcc.Tabs(id='tabs-example', value='tab-1', children=[
        dcc.Tab(label='Data', value='tab-1'),
        dcc.Tab(label='Parameters', value='tab-2'),
        dcc.Tab(label='Run', value='tab-3'),
        dcc.Tab(label='Tools', value='tab-4'),
    ]),
    html.Div(id='tabs-example-content')
])

@app.callback(Output('tabs-example-content', 'children'),
              [Input('tabs-example', 'value')])
def render_content(tab):
    if tab == 'tab-1':
        return html.Div([
            html.H3('Help: Input data will be here')
        ])
    elif tab == 'tab-2':
        return html.Div([
            html.H3('Help: Parameters will be here')
        ])
    elif tab == 'tab-3':
        return html.Div([
            html.H3('Help: Run will be here')
        ])
    elif tab == 'tab-4':
        return html.Div([
            html.H3('Help: Additional tools will be here')
        ])


if __name__ == '__main__':
    app.run_server(debug=True)