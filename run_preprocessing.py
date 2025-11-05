import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import joblib  # for saving the model

def load_data():
    df = pd.read_csv("data/sample_data.csv")
    print("Data loaded successfully!")
    return df

def preprocess_data(df):
    # Normalize the Score column (example)
    df["Score"] = (df["Score"] - df["Score"].min()) / (df["Score"].max() - df["Score"].min())
    print("Preprocessing done!")
    return df

def train_and_test(df):
    # Use Age to predict Score (simple regression example)
    X = df[["Age"]]
    y = df["Score"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    score = r2_score(y_test, y_pred)
    print(f"\nModel R² Score: {score:.3f}")

    # Save the trained model
    joblib.dump(model, "data/model.pkl")
    print("Model saved to data/model.pkl")

    # Save train/test data too
    X_train["Score"] = y_train
    X_test["Score"] = y_test
    X_train.to_csv("data/train.csv", index=False)
    X_test.to_csv("data/test.csv", index=False)
    print("Train/test data saved.")

# --- main execution ---
df = load_data()
df = preprocess_data(df)
train_and_test(df)
