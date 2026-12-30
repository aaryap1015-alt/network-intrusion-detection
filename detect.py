import sys
import pickle
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/test.csv"
df = pd.read_csv(path)

with open("model.pkl", "rb") as f:
    saved = pickle.load(f)
model = saved["model"]
columns = saved["columns"]

with open("attack_type_model.pkl", "rb") as f:
    type_saved = pickle.load(f)
type_model = type_saved["model"]

drop_cols = [c for c in ["id", "attack_cat", "label"] if c in df.columns]
x = pd.get_dummies(df.drop(columns=drop_cols), columns=["proto", "service", "state"])
x = x.reindex(columns=columns, fill_value=0)

pred = model.predict(x)
proba = model.predict_proba(x)[:, 1]
types = type_model.predict(x)

out = pd.DataFrame()
out["row"] = range(1, len(df) + 1)
out["proto"] = df["proto"]
out["service"] = df["service"]
out["state"] = df["state"]
out["prediction"] = ["ATTACK" if p == 1 else "NORMAL" for p in pred]
out["attack_confidence_pct"] = (proba * 100).round(1)
out["predicted_attack_type"] = types
if "attack_cat" in df.columns:
    out["actual_attack_cat"] = df["attack_cat"]
if "label" in df.columns:
    out["actual_label"] = df["label"]

attacks = out[out["prediction"] == "ATTACK"].sort_values("attack_confidence_pct", ascending=False)
attacks.to_csv("alerts.csv", index=False)

print("=" * 60)
print("NETWORK INTRUSION DETECTION REPORT - by Aarya Patil")
print("=" * 60)
print("File checked      :", path)
print("Total flows       :", len(df))
print("Predicted ATTACK  :", int((pred == 1).sum()))
print("Predicted NORMAL  :", int((pred == 0).sum()))
print()
print("Top predicted attack types:")
print(attacks["predicted_attack_type"].value_counts().head(10))
print()
print("Highest confidence alerts (top 10):")
print(attacks.head(10).to_string(index=False))
print()
print("All alerts saved to alerts.csv")
