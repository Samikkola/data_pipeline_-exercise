#TODO:Visualize data from DB with dash/plotly
#By competition?
#Countries?

from dash import Dash, html
from sqlalchemy import create_engine
from config import DATABASE_URL
import pandas as pd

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
    html.Div(children='My First App with Data'),  
]

if __name__ == '__main__':
    app.run(debug=True)