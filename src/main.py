from preprocess import load_data
from evaluation import evaluate

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = load_data()

df['sex'] = df['sex'].astype('category').cat.codes
df['dataset'] = df['dataset'].astype('category').cat.codes
df['cp'] = df['cp'].astype('category').cat.codes
df['fbs'] = df['fbs'].astype('category').cat.codes
df['restecg'] = df['restecg'].astype('category').cat.codes
df['exang'] = df['exang'].astype('category').cat.codes
df['slope'] = df['slope'].astype('category').cat.codes
df['thal'] = df['thal'].astype('category').cat.codes

df = df.drop(columns=['id', 'num'])

X = df.drop('target', axis=1)
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = DecisionTreeClassifier(
    random_state=42
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

evaluate(
    y_test,
    predictions
)