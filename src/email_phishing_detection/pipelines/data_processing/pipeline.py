
from kedro.pipeline import Pipeline, node, pipeline

from .nodes import preprocess_data


def create_pipeline(**kwargs) -> Pipeline:
    return pipeline(
        [
            node(
                func=preprocess_data,
                inputs="email_phishing",
                outputs="processed_email_phishing",
                name="preprocess_email_phishing",
            )
        ]
    )
