from dash import Dash, html, dcc
import pandas as pd
import plotly.express as px


app = Dash()



df = pd.read_csv("messdaten.csv")
speed = df["Geschwindigkeit"]
print(speed)






fig = px.line(df, 
              x=df["Zeit"], 
              y=df["Geschwindigkeit"],
              facet_row="Geschwindigkeit",
              color="Geschwindigkeit"
            ) # Liniendiagramm



app.layout = html.Div(
    children = [
        html.H1(
            children = "Dashboard-App vom Team Tiguan",
            style = {"textAlign": "center"}
        ),
        dcc.Graph(figure=fig) # Graph-Komponente bettet Diagramm ein        
    ]
)

if __name__ == '__main__':
    app.run(debug=True)