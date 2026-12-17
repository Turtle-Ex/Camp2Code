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

from dash import Dash, dcc, html, Input, Output, ctx, State, callback
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc
from dash.dependencies import Input, Output
import threading
from main import starte_fahrmodus

stop_event = threading.Event()
fahr_thread = None


'''Methode zum Einlesen der Messdaten aus der CSV-Datei und Erzeugen der Grafiken für die Dash-App'''

def get_data():
    df = pd.read_csv("messdaten.csv")
    speed = df["Geschwindigkeit"]
    direction = df["Fahrtrichtung"]
    steering_angle = df["Lenkwinkel"]
    distance = df["Abstand"]
    # print(speed)
    return speed, direction, steering_angle, distance

def generate_figure(dataframe, y):
    figure = px.line (dataframe,
                      x=dataframe["Zeit"], 
                      y=dataframe[y],
                      title=f"<b>Zeitlicher Verlauf von {y}</b>",
                      )
    figure.update_layout(
        title_x=0.5,                  # 0.5 = zentriert, 0 = linksbündig (Standard)
        title_font_size=20,
    )
    return figure

# fig = px.line(df, 
#               x=df["Zeit"], 
#               y=df["Geschwindigkeit"],
#             #   facet_row="Geschwindigkeit",
#             #   color="Geschwindigkeit"
#             ) # Liniendiagramm

'''Daten einlesen und KPIs berechnen'''

df = pd.read_csv("messdaten.csv")
df_filtered = df[df["Abstand"]>0]
df2 = pd.read_csv("fahrdaten.csv")

min_speed = df2["min_speed"].item()
max_speed = df2["max_speed"].item()
mean_speed = (df2["mean_speed"]).round(2).item()
driving_distance = (df2["driving_distance"]).round(2).item()
driving_time = (df2["driving_time"]).round(2).item()

# print(f"{min_speed} m/s")

'''Grafiken für die Dash-App erzeugen'''

fig_speed = generate_figure(df_filtered, "Geschwindigkeit")
fig_angle = generate_figure(df_filtered, "Lenkwinkel")
fig_direction = generate_figure(df_filtered, "Fahrtrichtung")
fig_distance = generate_figure(df_filtered, "Abstand")

'''Layout der Dash-App definieren'''

# app = Dash()
app = Dash(external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = html.Div(
    children = [
        html.H1(
            children = "Dashboard-App vom Team Tiguan",
            style = {"textAlign": "center"}
        ),

        #KPI Kacheln
        dbc.Row([
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("minimale Geschwindigkeit"),
                        html.H2(f"{min_speed} m/s")
                    ])
                ),
                # width=4
            ),

            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("maximale Geschwindigkeit"),
                        html.H2(f"{max_speed} m/s")
                    ])
                ),
                # width=4
            ),
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Durchschnittsgeschwindigkeit"),
                        html.H2(f"{mean_speed} m/s")
                    ])
                ),
                # width=4
            ),
             dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Fahrstrecke"),
                        html.H2(f"{driving_distance} cm")
                    ])
                ),
                # width=6
            ),
             dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Fahrdauer"),
                        html.H2(f"{driving_time} s")
                    ])
                ),
                # width=6
            ),      
        ]),

        #Grafiken  

        dbc.Row([ 
            dbc.Col(
                dcc.Graph(figure=fig_speed),
                width=6,
            ),                 
            dbc.Col(dcc.Graph(figure=fig_angle),
                width=6,
            ),                 
        ]),         
        dbc.Row([         
            dbc.Col(dcc.Graph(figure=fig_direction),
                width=6,
            ),
            dbc.Col(dcc.Graph(figure=fig_distance),
                width=6,
            )
        ]),

        #Dropdown-Menü

        dcc.Dropdown(id='dropdown',
             options=[{'label': 'Geschwindigkeit', 'value': 'Geschwindigkeit'},
                {'label': 'Lenkwinkel', 'value': 'Lenkwinkel'},
                 {'label': 'Fahrtrichtung', 'value': 'Fahrtrichtung'},
                 {'label': 'Abstand', 'value': 'Abstand'}],
                 value='Geschwindigkeit'),
        dcc.Graph(id='line_plot'),

        dcc.Dropdown(id='Fahrmodus',
                     options=[
                         {'label': 'Fahrmodus 1 - Vorwärts und Rückwärts', 'value': '1'},
                         {'label': 'Fahrmodus 2 - Kreisfahrt mit maximalem Lenkwinkel', 'value': '2'},
                         {'label': 'Fahrmodus 3 - Vorwärtsfahrt bis Hindernis', 'value': '3'},
                         {'label': 'Fahrmodus 4 - Erkundungstour', 'value': '4'},
                         {'label': 'Fahrmodus 5 - Linienverfolgung', 'value': '5'},
                         {'label': 'Fahrmodus 6 - Erweiterte Linienverfolgung', 'value': '6'},
                         {'label': 'Erweiterte Linienverfolgung mit Hindernisserkennung', 'value': '7'}
                         ],
                         value='1'),
        
        dcc.Button('Start', id='btn-nclicks-1', n_clicks=0),
        dcc.Button('Stop', id='btn-nclicks-2', n_clicks=0),
        html.Div(id='container-button-timestamp'),
        
        
 
        ])    


'''Callback-Funktion für das Dropdown-Menü und Funktion zur Aktualisierung der Grafik basierend auf der Auswahl im Dropdown-Menü'''

from dash import Dash, dcc, html, Input, Output, ctx, State, callback
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc
from dash.dependencies import Input, Output


'''Methode zum Einlesen der Messdaten aus der CSV-Datei und Erzeugen der Grafiken für die Dash-App'''

def get_data():
    df = pd.read_csv("messdaten.csv")
    speed = df["Geschwindigkeit"]
    direction = df["Fahrtrichtung"]
    steering_angle = df["Lenkwinkel"]
    distance = df["Abstand"]
    # print(speed)
    return speed, direction, steering_angle, distance

def generate_figure(dataframe, y):
    figure = px.line (dataframe,
                      x=dataframe["Zeit"], 
                      y=dataframe[y],
                      title=f"<b>Zeitlicher Verlauf von {y}</b>",
                      )
    figure.update_layout(
        title_x=0.5,                  # 0.5 = zentriert, 0 = linksbündig (Standard)
        title_font_size=20,
    )
    return figure

# fig = px.line(df, 
#               x=df["Zeit"], 
#               y=df["Geschwindigkeit"],
#             #   facet_row="Geschwindigkeit",
#             #   color="Geschwindigkeit"
#             ) # Liniendiagramm

'''Daten einlesen und KPIs berechnen'''

df = pd.read_csv("messdaten.csv")
df_filtered = df[df["Abstand"]>0]
df2 = pd.read_csv("fahrdaten.csv")

min_speed = df2["min_speed"].item()
max_speed = df2["max_speed"].item()
mean_speed = (df2["mean_speed"]).round(2).item()
driving_distance = (df2["driving_distance"]).round(2).item()
driving_time = (df2["driving_time"]).round(2).item()

# print(f"{min_speed} m/s")

'''Grafiken für die Dash-App erzeugen'''

fig_speed = generate_figure(df_filtered, "Geschwindigkeit")
fig_angle = generate_figure(df_filtered, "Lenkwinkel")
fig_direction = generate_figure(df_filtered, "Fahrtrichtung")
fig_distance = generate_figure(df_filtered, "Abstand")

'''Layout der Dash-App definieren'''

# app = Dash()
app = Dash(external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = html.Div(
    children = [
        html.H1(
            children = "Dashboard-App vom Team Tiguan",
            style = {"textAlign": "center"}
        ),

        #KPI Kacheln
        dbc.Row([
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("minimale Geschwindigkeit"),
                        html.H2(f"{min_speed} m/s")
                    ])
                ),
                # width=4
            ),

            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("maximale Geschwindigkeit"),
                        html.H2(f"{max_speed} m/s")
                    ])
                ),
                # width=4
            ),
            dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Durchschnittsgeschwindigkeit"),
                        html.H2(f"{mean_speed} m/s")
                    ])
                ),
                # width=4
            ),
             dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Fahrstrecke"),
                        html.H2(f"{driving_distance} cm")
                    ])
                ),
                # width=6
            ),
             dbc.Col(
                dbc.Card(
                    dbc.CardBody([
                        html.H4("Fahrdauer"),
                        html.H2(f"{driving_time} s")
                    ])
                ),
                # width=6
            ),      
        ]),

        #Grafiken  

        dbc.Row([ 
            dbc.Col(
                dcc.Graph(figure=fig_speed),
                width=6,
            ),                 
            dbc.Col(dcc.Graph(figure=fig_angle),
                width=6,
            ),                 
        ]),         
        dbc.Row([         
            dbc.Col(dcc.Graph(figure=fig_direction),
                width=6,
            ),
            dbc.Col(dcc.Graph(figure=fig_distance),
                width=6,
            )
        ]),

        #Dropdown-Menü

        dcc.Dropdown(id='dropdown',
             options=[{'label': 'Geschwindigkeit', 'value': 'Geschwindigkeit'},
                {'label': 'Lenkwinkel', 'value': 'Lenkwinkel'},
                 {'label': 'Fahrtrichtung', 'value': 'Fahrtrichtung'},
                 {'label': 'Abstand', 'value': 'Abstand'}],
                 value='Geschwindigkeit'),
        dcc.Graph(id='line_plot'),

        dcc.Dropdown(id='Fahrmodus',
                     options=[
                         {'label': 'Fahrmodus 1 - Vorwärts und Rückwärts', 'value': '1'},
                         {'label': 'Fahrmodus 2 - Kreisfahrt mit maximalem Lenkwinkel', 'value': '2'},
                         {'label': 'Fahrmodus 3 - Vorwärtsfahrt bis Hindernis', 'value': '3'},
                         {'label': 'Fahrmodus 4 - Erkundungstour', 'value': '4'},
                         {'label': 'Fahrmodus 5 - Linienverfolgung', 'value': '5'},
                         {'label': 'Fahrmodus 6 - Erweiterte Linienverfolgung', 'value': '6'},
                         {'label': 'Fahrmodus 7 - Erweiterte Linienverfolgung mit Hindernisserkennung', 'value': '7'}
                         ],
                         value='1'),
        
        dcc.Button('Start', id='btn-nclicks-1', n_clicks=0),
        dcc.Button('Stop', id='btn-nclicks-2', n_clicks=0),
        html.Div(id='container-button-timestamp'),
  
        ])    


'''Callback-Funktion für das Dropdown-Menü und Funktion zur Aktualisierung der Grafik basierend auf der Auswahl im Dropdown-Menü'''

# Callback für die Grafikauswahl

@app.callback(Output(component_id='line_plot', component_property='figure'),
                Input(component_id='dropdown', component_property='value'))
def graph_update(value_of_input_component):
    print(value_of_input_component)
    fig = px.line(df, x=df['Zeit'], y=df[value_of_input_component], 
                  title=f"<b>Zeitliche Verlauf von {value_of_input_component}</b>")
    return fig

# @app.callback(Output(component_id='line_plot', component_property='figure'),
#                 Input(component_id='Fahrmodus', component_property='value'))




@app.callback(
    Output('container-button-timestamp', 'children'),
    Input('btn-nclicks-1', 'n_clicks'),
    Input('btn-nclicks-2', 'n_clicks'),
    State('Fahrmodus', 'value'),
    prevent_initial_call=True
)
def displayClick(btn1, btn2, fahrmodus):

    global fahr_thread

    # START
    if ctx.triggered_id == 'btn-nclicks-1':

        if fahr_thread is not None and fahr_thread.is_alive():
            return "Es läuft bereits ein Fahrmodus!"

        stop_event.clear()

        fahr_thread = threading.Thread(
            target=starte_fahrmodus,
            args=(int(fahrmodus), stop_event),
            daemon=True
        )

        fahr_thread.start()

        return f"Fahrmodus {fahrmodus} gestartet"

    # STOP
    elif ctx.triggered_id == 'btn-nclicks-2':

        stop_event.set()

        return "Stop angefordert"

    return "Bereit"


if __name__ == '__main__':
    app.run(debug=False)