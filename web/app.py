from flask import Flask, render_template, jsonify
import pandas as pd
import glob

app = Flask(__name__, template_folder="templates")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/agg")
def api_agg():
    files = glob.glob("../outputs/agg_by_location/*.csv")
    if not files:
        return jsonify({"error": "Rode etl_batch.py primeiro."}), 404
    df = pd.read_csv(files[0])
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
