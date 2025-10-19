from flask import Flask, render_template
import pandas as pd
import plotly.express as px
import plotly
import json
import os
import shutil

app = Flask(__name__)

# Caminho absoluto do CSV
OUTPUTS_DIR = r"C:\Users\Wes\Documents\SmartTraffic\outputs"
CSV_FILE = os.path.join(OUTPUTS_DIR, "agg_by_location.csv")

# --- Garantir que a pasta exista ---
os.makedirs(OUTPUTS_DIR, exist_ok=True)

# --- Verifica se o CSV existe, se não tenta copiar de outra pasta ---
SOURCE_CSV = r"C:\Users\Wes\Documents\SmartTraffic\web\agg_by_location.csv"
if not os.path.exists(CSV_FILE):
    if os.path.exists(SOURCE_CSV):
        shutil.copy(SOURCE_CSV, CSV_FILE)
    else:
        # Arquivo não encontrado, cria um CSV de exemplo para teste
        import pandas as pd
        df_example = pd.DataFrame({
            "location": ["A", "B", "C"],
            "avg_speed": [50, 40, 60],
            "max_flow": [200, 150, 300],
            "avg_occupancy": [0.5, 0.6, 0.4]
        })
        df_example.to_csv(CSV_FILE, index=False)

@app.route('/')
def index():
    # Lê o CSV
    df = pd.read_csv(CSV_FILE)

    # --- Indicadores resumidos ---
    avg_speed = round(df['avg_speed'].mean(), 1)
    max_flow = df['max_flow'].max()
    avg_occupancy = round(df['avg_occupancy'].mean(), 2)

    # --- Gráficos ---
    fig_speed = px.bar(df, x='location', y='avg_speed', 
                       title='Velocidade Média por Local',
                       labels={'avg_speed':'Velocidade Média (km/h)', 'location':'Cruzamento'},
                       color='avg_speed', color_continuous_scale='Viridis')
    speed_graph = json.dumps(fig_speed, cls=plotly.utils.PlotlyJSONEncoder)

    fig_flow = px.line(df, x='location', y='max_flow', 
                       title='Fluxo Máximo por Local',
                       labels={'max_flow':'Fluxo Máximo (veículos)', 'location':'Cruzamento'},
                       markers=True)
    flow_graph = json.dumps(fig_flow, cls=plotly.utils.PlotlyJSONEncoder)

    fig_occupancy = px.scatter(df, x='location', y='avg_occupancy', 
                               size='avg_occupancy', 
                               title='Ocupação Média por Cruzamento',
                               labels={'avg_occupancy':'Ocupação Média', 'location':'Cruzamento'},
                               color='avg_occupancy', color_continuous_scale='Inferno')
    occupancy_graph = json.dumps(fig_occupancy, cls=plotly.utils.PlotlyJSONEncoder)

    return render_template('index.html',
                           avg_speed=avg_speed,
                           max_flow=max_flow,
                           avg_occupancy=avg_occupancy,
                           speed_graph=speed_graph,
                           flow_graph=flow_graph,
                           occupancy_graph=occupancy_graph)

if __name__ == '__main__':
    app.run(debug=True)
