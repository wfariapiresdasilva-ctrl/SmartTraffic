SmartTraffic  – Monitoramento Urbano Inteligente

SmartTraffic é um sistema de monitoramento e análise de tráfego urbano, desenvolvido em Python, com processamento distribuído usando Apache Spark, visualizações interativas com Plotly e interface web com Flask.  
O objetivo é gerar indicadores confiáveis e gráficos interativos para apoiar decisões sobre o tráfego urbano.

---

Objetivos do Projeto

1. Processar grandes volumes de dados de sensores de tráfego com Apache Spark.
2. Gerar agregações por localização (velocidade média, fluxo máximo, ocupação média).
3. Criar um dashboard interativo para análise visual dos indicadores.
4. Demonstrar aplicação prática de ETL, Big Data e visualização em Python.

---

Tecnologias e Ferramentas

| Camada            | Tecnologia                     | Função |
|-------------------|--------------------------------|-------|
| Processamento     | Apache Spark + PySpark     | ETL distribuído e agregações |
| Manipulação       | Pandas                     | Leitura e pré-processamento de CSV |
| Visualização      | Plotly                     | Gráficos interativos |
| Backend Web       | Flask                     | Servir dashboard |
| Frontend          | HTML/CSS                   | Layout do dashboard |

---

Arquitetura do Projeto

SmartTraffic/
├── etl/
│ └── etl_batch.py # Pipeline Spark: processa dados e gera CSV
├── outputs/
│ └── agg_by_location.csv # CSV gerado pelo ETL
├── web/
│ ├── app.py # Aplicação Flask
│ ├── templates/
│ │ └── index.html # Template HTML do dashboard
│ └── static/
│ └── style.css # CSS da interface
├── venv/ # Ambiente virtual Python
├── requirements.txt # Dependências do projeto
└── README.md


Fluxo resumido:
> 1. ETL Spark lê dados brutos → 2. Gera CSV agregando por cruzamento → 3. Flask lê CSV → 4. Plotly gera gráficos interativos → 5. Dashboard web exibe resultados.

---

Indicadores e Gráficos

- Velocidade Média (avg_speed) – barras coloridas por cruzamento
- Fluxo Máximo (max_flow) – linha mostrando pico de veículos
- Ocupação Média (avg_occupancy) – scatter plot com tamanho e cor proporcional

---

Como Rodar o Projeto

1. Clonar repositório
```bash
git clone https://github.com/wfariapiresdasilva-ctrl/SmartTraffic.git
cd SmartTraffic

2. Criar e ativar ambiente virtual
python -m venv venv
.\venv\Scripts\Activate.ps1

3. Instalar dependências
pip install -r requirements.txt

4. Rodar ETL Spark (gerar CSV)
python etl/etl_batch.py

5. Rodar dashboard Flask
python web/app.py

Acesse: http://127.0.0.1:5000 

OBS.:
Apache Spark: otimiza o processamento de grandes datasets, essencial para trabalhar com dados urbanos distribuídos.

ETL: limpa, transforma e agrega os dados antes de exibição.

Plotly + Flask: fornece dashboards interativos sem necessidade de ferramentas externas.

Estrutura modular: permite manutenção, atualização ou expansão para novos indicadores facilmente.
