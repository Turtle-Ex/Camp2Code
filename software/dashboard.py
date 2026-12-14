'''
Anforderungen:

Visualiserung der Fahrdaten mit Dash: Die aufgezeichneten Daten sollen mittels einer
App visualisiert werden können. Dazu ist eine App mit Ploty Dash zu entwickeln.

    • Dash Stufe 1: Eine erste Entwicklungsstufe der App soll eine passende Überschrift und
    KPIs (z.B. in Form von Karten) in der App angezeigt werden. Folgende KPIs sollen basierend
    auf den aufgezeichneten Fahrdaten ermittelt und angezeigt werden:
        – die maximale Geschwindigkeit,
        – die minimale Geschwindigkeit
        – die Durchschnittsgeschwindigkeit, sowie
        – die zurückgelegte Gesamtfahrstecke und
        – Gesamtfahrzeit.
    Dabei soll der gesetzt Werte der Geschwindigkeit wie eine echte Geschwindigkeit (mit
    Einheit) behandelt werden. Entsprechend ergibt sich die Strecke aus dem Produkt von
    Geschwindigkeit und Fahrzeit. Die Einheit der Geschwindigkeit kann vernachlässigt bzw.
    muss nicht ermittelt werden. Berücksichtigen Sie, dass die konkrete Berechung der KPIs
    aus der Art der Aufzeichnung der Fahrdaten ergeben kann.

    • Dash Stufe 2: Die zeitliche Entwicklung ausgewählter Fahrdaten soll grafisch dargestellt
    werden.

    • Dash Stufe 3: Die App soll um ein interaktives Dropdown‑Menü erweitert werden. Damit
    sollen die jeweiligen Fahrdaten für die Darstellung der zeitlichen Entwicklung gewählt
    werden können.
'''

from dash import Dash, html, dcc
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc



# app = Dash()
app = Dash(external_stylesheets=[dbc.themes.BOOTSTRAP])

def get_data():
    df = pd.read_csv("messdaten.csv")
    speed = df["Geschwindigkeit"]
    direction = df["Fahrtrichtung"]
    steering_angle = df["Lenkwinkel"]
    distance = df["Abstand"]
    # print(speed)
    return speed, direction, steering_angle, distance



# speed, direction, steering_angle, distance = get_data()
df = pd.read_csv("messdaten.csv")
df2 = pd.read_csv("fahrdaten.csv")

min_speed = df2["min_speed"].item()
max_speed = df2["max_speed"].item()
mean_speed = (df2["mean_speed"]).round(2).item()
driving_distance = (df2["driving_distance"]).round(2).item()
driving_time = (df2["driving_time"]).round(2).item()

# print(f"{min_speed} m/s")

def generate_figure(dataframe, y):
    figure = px.line (dataframe,
                      x=df["Zeit"], 
                      y=df[y],
                      )
    return figure

# fig = px.line(df, 
#               x=df["Zeit"], 
#               y=df["Geschwindigkeit"],
#             #   facet_row="Geschwindigkeit",
#             #   color="Geschwindigkeit"
#             ) # Liniendiagramm

fig_speed = generate_figure(df, "Geschwindigkeit")
fig_angle = generate_figure(df, "Lenkwinkel")

app.layout = html.Div(
    children = [
        html.H1(
            children = "Dashboard-App vom Team Tiguan",
            style = {"textAlign": "center"}
        ),

        # KPI Kacheln
        dbc.Row([
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("minimale Geschwindigkeit"),
                        html.H2(f"{min_speed} m/s")
                    ])
                ),
                width=6
            ),

            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("maximale Geschwindigkeit"),
                        html.H2(f"{max_speed} m/s")
                    ])
                ),
                width=6
            ),
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Durchschnittsgeschwindigkeit"),
                        html.H2(f"{mean_speed} m/s")
                    ])
                ),
                width=6
            ),
             dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Fahrstrecke"),
                        html.H2(f"{driving_distance} cm")
                    ])
                ),
                width=6
            ),
             dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Fahrdauer"),
                        html.H2(f"{driving_time} s")
                    ])
                ),
                width=6
            ),

        # Grafiken
        dcc.Graph(figure=fig_speed), # Graph-Komponente bettet Diagramm ein   
        dcc.Graph(figure=fig_angle),
 
        ])
      
        # dbc.Card(
        #     dbc.CardBody([
        #         html.H5("max Speed", className="card-title"),
        #         html.P(max_speed, className="card-text fs-2 fw-bold")
        #         ])
        #     ),
        #     dbc.CardBody([
        #         html.H5("min Speed", className="card-title"),
        #         html.P(min_speed, className="card-text fs-2 fw-bold")
        #         ])
            ]
)

if __name__ == '__main__':
    app.run(debug=True)