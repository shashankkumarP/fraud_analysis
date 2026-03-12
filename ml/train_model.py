import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report
import joblib

df = pd.read_csv('../creditcard.csv')

x = df.drop('Class', axis=1)
y = df['Class']

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

x_train, x_test, y_train, y_test = train_test_split(
    x_scaled,y, test_size=0.2, random_state=42
)
model = RandomForestClassifier(n_estimators=100)
model.fit(x_train, y_train)
prediction = model.predict(x_test)
print(classification_report(y_test, prediction))
joblib.dump(model, "../ml/fraud_model.pkl")
joblib.dump(scaler, "../ml/scaler.pkl")


