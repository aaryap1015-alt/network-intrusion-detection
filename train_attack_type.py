import pandas as pd
import pickle
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")
drop_cols = ["id", "attack_cat", "label"]
x_train = pd.get_dummies(train.drop(columns=drop_cols), columns=["proto", "service", "state"])
x_test = pd.get_dummies(test.drop(columns=drop_cols), columns=["proto", "service", "state"])
x_test = x_test.reindex(columns=x_train.columns, fill_value=0)

model = HistGradientBoostingClassifier(random_state=42)
print("Training attack-type model... wait karo")
model.fit(x_train, train["attack_cat"])
pred = model.predict(x_test)
print()
print("Attack-type accuracy:", round(accuracy_score(test["attack_cat"], pred) * 100, 2), "%")
print(classification_report(test["attack_cat"], pred, zero_division=0))

with open("attack_type_model.pkl", "wb") as f:
    pickle.dump({"model": model, "columns": list(x_train.columns)}, f)
print("Saved: attack_type_model.pkl")
