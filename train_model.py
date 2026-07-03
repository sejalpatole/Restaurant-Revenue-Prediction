import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load Dataset
df = pd.read_csv("restaurant_revenue_dataset_10000.csv")

# Features & Target
X = df.drop("Annual_Revenue", axis=1)
y = df["Annual_Revenue"]

# One-Hot Encoding
X = pd.get_dummies(
    X,
    columns=["City", "Cuisine_Type", "Delivery_Service"],
    drop_first=True
)

# Save feature names
feature_names = X.columns.tolist()

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = LinearRegression()
model.fit(X_train, y_train)

# Save Model
joblib.dump(model, "model/model.pkl")

# Save Feature Names
joblib.dump(feature_names, "model/feature_names.pkl")

print("✅ Model Saved Successfully!")