import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")
drop_cols = ["id", "attack_cat", "label"]
x_train = pd.get_dummies(train.drop(columns=drop_cols), columns=["proto", "service", "state"])
x_test = pd.get_dummies(test.drop(columns=drop_cols), columns=["proto", "service", "state"])
x_test = x_test.reindex(columns=x_train.columns, fill_value=0)

model = HistGradientBoostingClassifier(random_state=42)
print("Training HistGradientBoosting... wait karo")
model.fit(x_train, train["label"])
pred = model.predict(x_test)
print()
print("Test accuracy:", round(accuracy_score(test["label"], pred) * 100, 2), "%")
print(confusion_matrix(test["label"], pred))
print(classification_report(test["label"], pred, target_names=["Normal", "Attack"]))
