import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)


def split_data(data: pd.DataFrame, parameters: dict):

    X = data.drop(columns=["label"])
    y = data["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=parameters["test_size"],
        random_state=parameters["random_state"],
        stratify=y
    )

    return X_train, X_test, y_train, y_test


def train_logistic_regression(X_train, y_train, parameters: dict):

    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(**parameters)
    )

    model.fit(X_train, y_train)

    return model


def train_random_forest(X_train, y_train, parameters: dict):

    model = RandomForestClassifier(**parameters)

    model.fit(X_train, y_train)

    return model


def evaluate_model(model, X_test, y_test):

    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, zero_division=0),
        "recall": recall_score(y_test, y_pred, zero_division=0),
        "f1_score": f1_score(y_test, y_pred, zero_division=0),
        "roc_auc": roc_auc_score(y_test, y_prob)
    }

    print(metrics)
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))

    return metrics