import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# ----------------------------
# 1. LOAD DATASET
# ----------------------------
df = pd.read_csv("data/weather.csv", low_memory=False)

print("First 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns)

# ----------------------------
# 2. HANDLE MISSING VALUES
# ----------------------------
df["tmin"] = df["tmin"].fillna(df["tmin"].median())
df["tmax"] = df["tmax"].fillna(df["tmax"].median())
df["prcp"] = df["prcp"].fillna(0)
df["wspd"] = df["wspd"].fillna(df["wspd"].median())
df["pres"] = df["pres"].fillna(df["pres"].median())

# Target column also ensure no missing values
df["tavg"] = df["tavg"].fillna(df["tavg"].median())

# ----------------------------
# 3. FEATURES & TARGET
# ----------------------------
X = df[["tmin", "tmax", "prcp", "wspd", "pres"]]
y = df["tavg"]

# ----------------------------
# 4. TRAIN-TEST SPLIT
# ----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# 5. TRAIN MODEL
# ----------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# ----------------------------
# 6. EVALUATE MODEL
# ----------------------------
y_pred = model.predict(X_test)

print("\nModel Performance:")
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# ----------------------------
# 7. SAVE MODEL
# ----------------------------
pickle.dump(model, open("model.pkl", "wb"))

print("\nModel saved successfully as model.pkl")