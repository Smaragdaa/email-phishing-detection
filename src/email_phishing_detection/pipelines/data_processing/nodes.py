
import pandas as pd


def preprocess_data(data: pd.DataFrame) -> pd.DataFrame:
    # Remove rows with missing values
    data = data.dropna()

    # Keep only valid target labels
    data = data[data["label"].isin([0, 1])]

    return data
