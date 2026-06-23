import pandas as pd

def load_data():

    df = pd.read_csv("../dataset/heart_disease_uci.csv")

    print("Dataset Shape:")
    print(df.shape)

    print("\nMissing Values Before Cleaning:")
    print(df.isnull().sum())

    # Fill numerical columns with median
    df['trestbps'] = df['trestbps'].fillna(df['trestbps'].median())
    df['chol'] = df['chol'].fillna(df['chol'].median())
    df['thalch'] = df['thalch'].fillna(df['thalch'].median())
    df['oldpeak'] = df['oldpeak'].fillna(df['oldpeak'].median())

    # Fill categorical columns with mode
    df['fbs'] = df['fbs'].fillna(df['fbs'].mode()[0])
    df['restecg'] = df['restecg'].fillna(df['restecg'].mode()[0])
    df['exang'] = df['exang'].fillna(df['exang'].mode()[0])
    df['slope'] = df['slope'].fillna(df['slope'].mode()[0])
    df['ca'] = df['ca'].fillna(df['ca'].mode()[0])
    df['thal'] = df['thal'].fillna(df['thal'].mode()[0])

    print("\nMissing Values After Cleaning:")
    print(df.isnull().sum())

    # Convert target column
    df['target'] = df['num'].apply(
        lambda x: 0 if x == 0 else 1
    )

    return df