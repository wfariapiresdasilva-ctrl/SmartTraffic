from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, max

# Iniciar SparkSession
spark = SparkSession.builder \
    .appName("SmartTraffic ETL") \
    .master("local[*]") \
    .getOrCreate()

# --- Ler dados brutos ---
df = spark.read.csv("../data/traffic_sample.csv", header=True, inferSchema=True)

# Converter colunas necessárias
df = df.withColumn("speed", col("speed").cast("double")) \
       .withColumn("flow", col("flow").cast("int")) \
       .withColumn("occupancy", col("occupancy").cast("double"))

# --- Agregar dados por local ---
agg_df = df.groupBy("location").agg(
    avg("speed").alias("avg_speed"),
    max("flow").alias("max_flow"),
    avg("occupancy").alias("avg_occupancy")
)

# --- Salvar CSV para o painel ---
agg_df.coalesce(1).write.csv("../outputs/agg_by_location", mode="overwrite", header=True)

print("ETL finalizado com sucesso!")
