import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error

df = pd.read_csv("uber.csv")
df = df.dropna()

columns = [
    "pickup_longitude",
    "pickup_latitude",
    "dropoff_longitude",
    "dropoff_latitude",
    "fare_amount"
]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=columns)

sns.boxplot(x=df["fare_amount"])
plt.show()


df = df[
    (df["fare_amount"] > 0)
    & (df["pickup_latitude"].between(40, 42))
    & (df["dropoff_latitude"].between(40, 42))
    & (df["pickup_longitude"].between(-75, -73))
    & (df["dropoff_longitude"].between(-75, -73))
]

upper_limit = df["fare_amount"].quantile(0.99)
df = df[df["fare_amount"] <= upper_limit]

corr_matrix = df.corr(numeric_only=True)
print("Correlation with fare_amount:\n", corr_matrix["fare_amount"].sort_values(ascending=False))

plt.figure(figsize=(10, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()

X = df[columns[:-1]]
y = df["fare_amount"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=50, random_state=42, n_jobs=-1
    )
}

for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    r2 = r2_score(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    print("\n", name)
    print("R2 Score:", round(r2, 3))
    print("RMSE:", round(rmse, 3))