from preprocess import load_data
from rule_classifier import predict
from evaluation import evaluate

from sklearn.model_selection import train_test_split

df = load_data()

train_df, test_df = train_test_split(
    df,
    test_size=0.2,
    random_state=42
)

predictions = []

for index, row in test_df.iterrows():

    pred = predict(row)

    predictions.append(pred)

evaluate(
    test_df['target'],
    predictions
)   