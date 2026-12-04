import json
import os

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from prepare_data import LABEL, clean_data, load_data, split_features_label

NEWS_DREMPEL = 5


def split_data(df, test_size=0.2, seed=42):
    """Splits de data, met dezelfde verhouding overleden in train en test."""
    return train_test_split(df, test_size=test_size, stratify=df[LABEL], random_state=seed)


def baseline_news(test):
    """Voorspel overleden als NEWS de drempel haalt."""
    voorspelling = (test["NEWS"] >= NEWS_DREMPEL).astype(int)
    print("Baseline: NEWS >=", NEWS_DREMPEL)
    print(confusion_matrix(test[LABEL], voorspelling))
    print(classification_report(test[LABEL], voorspelling, zero_division=0))


def train_logistic(X_train, y_train):
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(class_weight="balanced", max_iter=1000),
    )
    model.fit(X_train, y_train)
    return model


def evaluate(model, X_test, y_test, naam):
    voorspelling = model.predict(X_test)
    print(naam)
    print(confusion_matrix(y_test, voorspelling))
    print(classification_report(y_test, voorspelling, zero_division=0))


def export_model(model, kolommen, pad="model/model.json"):
    scaler = model.named_steps["standardscaler"]
    logreg = model.named_steps["logisticregression"]
    spec = {
        "features": list(kolommen),
        "mean": scaler.mean_.tolist(),
        "scale": scaler.scale_.tolist(),
        "coef": logreg.coef_[0].tolist(),
        "intercept": float(logreg.intercept_[0]),
    }
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "w") as f:
        json.dump(spec, f, indent=2)


if __name__ == "__main__":
    df = clean_data(load_data())
    train, test = split_data(df)
    print(train.shape, test.shape)
    print(train[LABEL].value_counts())
    print(test[LABEL].value_counts())

    X_train, y_train = split_features_label(train)
    X_test, y_test = split_features_label(test)

    baseline_news(test)

    model = train_logistic(X_train, y_train)
    evaluate(model, X_test, y_test, "Logistische regressie")
    export_model(model, X_train.columns)