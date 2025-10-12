import pandas as pd
import os

DATA_FILE = "data/traffic_sample.csv"
OUTPUT_PATH = "outputs/agg_by_location"

os.makedirs(OUTPUT_PATH, exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["speed"] = df["speed"].astype(float)
df["flow"] = df["flow"].astype(int)
df["occupancy"] = df["occupancy"].astype(float)

agg = df.groupby("location").agg(
    avg_speed=("speed", "mean"),
    max_flow=("flow", "max"),
    avg_occupancy=("occupancy", "mean")
).reset_index()

agg.to_csv(os.path.join(OUTPUT_PATH, "agg_by_location.csv"), index=False)
print("ETL finalizado com sucesso!")
