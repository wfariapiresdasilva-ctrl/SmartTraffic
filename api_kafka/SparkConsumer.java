# SparkConsumer.py
# Demonstração de consumo de mensagens Kafka e processamento com Spark
# Para rodar de verdade, seria necessário ter Kafka e Spark ativos

from pyspark.sql import SparkSession

# Cria SparkSession
spark = SparkSession.builder.appName("DemoSparkConsumer").master("local[*]").getOrCreate()

# Simulação de dados recebidos do Kafka
demo_data = [
    {"location": "intersection-1", "speed": 45},
    {"location": "intersection-2", "speed": 30},
    {"location": "intersection-3", "speed": 20},
]

# Cria DataFrame Spark com os dados simulados
df = spark.createDataFrame(demo_data)

# Processamento simulado
df_agg = df.groupBy("location").avg("speed").withColumnRenamed("avg(speed)", "avg_speed")

print("Dados agregados simulados com Spark:")
df_agg.show()

spark.stop()
