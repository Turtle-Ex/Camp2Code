# from dash import Dash, dcc, html, Input, Output
# import plotly.express as px
# import pandas as pd

# # 1. Beispieldaten erstellen
# df = pd.DataFrame({
#     "Stadt": ["Berlin", "Hamburg", "München", "Berlin", "Hamburg", "München"],
#     "Produkt": ["Äpfel", "Äpfel", "Äpfel", "Bananen", "Bananen", "Bananen"],
#     "Umsatz": [120, 90, 150, 80, 110, 95]
# })

# # 2. App initialisieren
# app = Dash(__name__)

# # 3. Layout definieren
# app.layout = html.Div([
#     html.H1("Mein erstes Plotly-Dashboard"),
    
#     dcc.Dropdown(
#         id="produkt-filter",
#         options=[{"label": p, "value": p} for p in df["Produkt"].unique()],
#         value="Äpfel",
#         clearable=False
#     ),
    
#     dcc.Graph(id="umsatz-chart")
# ])

# # 4. Callback für Interaktivität
# @app.callback(
#     Output("umsatz-chart", "figure"),
#     Input("produkt-filter", "value")
# )
# def update_chart(gewaehltes_produkt):
#     gefilterte_daten = df[df["Produkt"] == gewaehltes_produkt]
#     fig = px.bar(
#         gefilterte_daten, 
#         x="Stadt", 
#         y="Umsatz", 
#         title=f"Umsatz für {gewaehltes_produkt}"
#     )
#     return fig

# # 5. Server starten
# # if __name__ == "__main__":
# #     app.run(debug=True)