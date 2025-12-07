#TODO:Visualize data from DB with dash/plotly
#By competition?
#Countries?

from dash import Dash, html, dcc, callback, Output, Input
import dash_ag_grid as dag
import plotly.express as px
from sqlalchemy import create_engine
import pandas as pd
from config import DATABASE_URL


def visualize_with_dash():
    #for db connection
    engine = create_engine(DATABASE_URL)

    try:
        df = pd.read_sql("SELECT * FROM country_win_percentage", engine)
        print(f"Shape of the dataframe: {df.shape}")
    except Exception as e:
        print("Fetching data failed:", e)

    #initialization
    app = Dash()

    # App layout
    app.layout = [
        html.Div(children='Win percentages by countries'),
        html.Hr(),
        html.Label("Select a metric to visualize:"),

        dcc.RadioItems(
            options=[
                {"label": "Matches", "value": "matches"},
                {"label": "Wins", "value": "wins"},
                {"label": "Win %", "value": "win_percentage"}
            ], 
        value='win_percentage', id='controls-and-radio-item'),

        dag.AgGrid(
            id="table",
            rowData=df.to_dict('records'),
            columnDefs=[{"field": i,"sortable": True, "filter": True} for i in df.columns],
            className="ag-theme-alpine",
            columnSize="sizeToFit",
            defaultColDef={"resizable": True},
            style={"height": "400px", "width": "80%", "margin": "auto"},
            #pagination=True,
            #paginationPageSize=20,
        ),
        dcc.Graph(id='controls-and-graph')
    
    ]

    # updating graph
    @callback(
        Output(component_id='controls-and-graph', component_property='figure'),
        Input(component_id='controls-and-radio-item', component_property='value')
    )
    def update_graph(col_chosen):

        top20 = df.nlargest(20, col_chosen)
        fig = px.bar(
            top20.sort_values(col_chosen),
            x='country', 
            y=col_chosen,
            title=f"Top 20 Countries by {col_chosen.replace('_', ' ').title()}",
        )

        fig.update_layout(
            xaxis_title="Country",
            yaxis_title=col_chosen.replace('_', ' ').title(),
            margin=dict(l=40, r=20, t=60, b=120),
            xaxis_tickangle=45,
            template="plotly_white"
        )
        return fig
    
    return app
