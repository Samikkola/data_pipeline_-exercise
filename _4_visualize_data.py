#TODO:Visualize data from DB with dash/plotly
#By competition?
#Countries?

from dash import Dash, html


#initialization
app = Dash()

# App layout
app.layout = [
    html.Div(children='My First App with Data'),  
]

if __name__ == '__main__':
    app.run(debug=True)