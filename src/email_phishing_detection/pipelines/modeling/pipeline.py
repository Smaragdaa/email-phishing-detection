from kedro.pipeline import Pipeline, node, pipeline

from .nodes import (
    split_data,
    train_logistic_regression,
    train_random_forest,
    evaluate_model
)


def create_pipeline(**kwargs) -> Pipeline:

    return pipeline(
        [
            node(
                func=split_data,
                inputs=[
                    "processed_email_phishing",
                    "params:data_split"
                ],
                outputs=[
                    "X_train",
                    "X_test",
                    "y_train",
                    "y_test"
                ],
                name="split_data_node"
            ),
            node(
                func=train_logistic_regression,
                inputs=[
                    "X_train",
                    "y_train",
                    "params:logistic_regression"
                ],
                outputs="logistic_regression_model",
                name="train_logistic_regression_node"
            ),
            node(
                func=train_random_forest,
                inputs=[
                    "X_train",
                    "y_train",
                    "params:random_forest"
                ],
                outputs="random_forest_model",
                name="train_random_forest_node"
            ),
            node(
                func=evaluate_model,
                inputs=[
                    "logistic_regression_model",
                    "X_test",
                    "y_test"
                ],
                outputs="logistic_regression_metrics",
                name="evaluate_logistic_regression_node"
            ),
            node(
                func=evaluate_model,
                inputs=[
                    "random_forest_model",
                    "X_test",
                    "y_test"
                ],
                outputs="random_forest_metrics",
                name="evaluate_random_forest_node"
            )
        ]
    )