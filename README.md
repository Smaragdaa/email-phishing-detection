# Email-phishing-detection
Email Phishing Detection – Data Science Fundamentals Final Project


## Project Overview and Motivation

This project aims to distinguish phishing emails from legitimate
emails using machine learning. Phishing is a significant cybersecurity
threat that can lead to financial losses and unauthorized access
to sensitive information.

We compare Logistic Regression and Random Forest using Kedro
to ensure a modular and reproducible workflow.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Smaragdaa/email-phishing-detection.git
   cd email-phishing-detection
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```
4. Download the [Email Phishing Dataset](https://www.kaggle.com/datasets/ethancratchley/email-phishing-dataset/data) and place the CSV file in:

   ```
   data/01_raw/email_phishing_data.csv
   ```

## Data Exploration and Preprocessing

**Files and folders:**
- EDA Notebook: `notebooks/01_eda.ipynb`
- Data Processing Pipeline: `src/email_phishing_detection/pipelines/data_processing/`
- Data Catalog: `conf/base/catalog.yml`

**Data Exploration**

The EDA was completed in `01_eda.ipynb`. We explored the dataset, checked missing values and duplicates, examined the class distribution and created visualizations for the main features. The dataset contains 524,846 emails and 9 columns. We found that 98.68% of the emails are safe and only 1.32% are phishing. The features also contain some very large values and none of them has a strong individual correlation with the target label. We decided to keep the duplicate rows because different emails can have the same feature values.

![Class Distribution](notebooks/figures/class_distribution.png)

**Data Preprocessing**

We created the `data_processing` Kedro pipeline. It contains a preprocessing node in `nodes.py`, which removes rows with missing values and keeps only valid labels (0 for safe emails and 1 for phishing emails). The pipeline is defined in `pipeline.py` and uses the raw dataset registered in `catalog.yml` to create the processed dataset.


## Model Training and Methodology

**Files and folders:**
- Modeling Pipeline: `src/email_phishing_detection/pipelines/modeling/`
- Evaluation Notebook: `notebooks/02_model_evaluation.ipynb`
- Model Parameters: `conf/base/parameters_modeling.yml`
- Trained Models: `data/06_models/`
- Evaluation Metrics: `data/08_reporting/`

The dataset was split into training (80%) and testing (20%) sets
using stratified sampling and a random state of 42.

- **Logistic Regression:** An interpretable baseline model using
  standardized features.
- **Random Forest:** A model capable of capturing nonlinear
  relationships, trained using 100 decision trees.

Both models use balanced class weights to address class imbalance.

### Model Configuration

| Parameter | Logistic Regression | Random Forest |
|---|---|---|
| Random state | 42 | 42 |
| Class weight | balanced | balanced |
| Maximum iterations | 1000 | - |
| Number of trees | - | 100 |
| Number of jobs | - | -1 |

Parameters are stored in `parameters_modeling.yml`, allowing configuration
changes without modifying the source code and improving reproducibility.

After introducing the YAML configuration, the pipeline was
executed again and produced identical evaluation results.

## Model Evaluation

Both models were evaluated on the same test dataset using accuracy, precision, recall, F1-score and ROC-AUC.

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 54.32% | 97.68% |
| Precision | 2.17% | 24.14% |
| Recall | 76.04% | 34.96% |
| F1-score | 4.22% | 28.56% |
| ROC-AUC | 0.698 | 0.864 |

### Model Performance Comparison

![Model Performance Comparison](notebooks/figures/model_comparison.png)

Random Forest outperformed Logistic Regression in accuracy,
precision, F1-score and ROC-AUC, while Logistic Regression
achieved higher recall.

Accuracy alone is misleading because classifying every email
as legitimate would achieve approximately 98.68% accuracy.

### ROC Curve Comparison

![ROC Curve Comparison](notebooks/figures/roc_curves.png)

Random Forest achieved a ROC-AUC of 0.864 compared to 0.698 for Logistic Regression, demonstrating a better overall ability to distinguish between phishing and legitimate emails across different classification thresholds.

### Confusion Matrices

![Confusion Matrices](notebooks/figures/confusion_matrices.png)

Logistic Regression detected 1,057 phishing emails with 47,616
false positives, while Random Forest detected 486 phishing
emails with only 1,527 false positives.

## Final Model Selection and Trade-offs

Random Forest was selected due to its higher precision,
F1-score and ROC-AUC, while producing fewer false positives.

However, its recall of 34.96% means that approximately 65%
of phishing emails remain undetected. Logistic Regression
offers higher recall but generates excessive false alarms.

The final selection depends on the relative costs of false
positives and false negatives.

## Kedro Pipeline

The project consists of two connected modular pipelines:

- `data_processing`
- `modeling`

The complete workflow includes six nodes:

1. Data preprocessing
2. Training and testing data split
3. Logistic Regression training
4. Random Forest training
5. Logistic Regression evaluation
6. Random Forest evaluation

The trained models and evaluation metrics are automatically saved through Kedro's Data Catalog (`catalog.yml`), while the data splitting settings and model hyperparameters are managed through `parameters_modeling.yml`.

Both pipelines are automatically discovered and combined into the default pipeline through `pipeline_registry.py`. The complete workflow was successfully executed, completing all six nodes in 6.6 seconds.

**Run the complete pipeline:**

```bash
kedro run
```

**Visualize the pipeline:**

```bash
kedro viz run
```

![Kedro Pipeline](notebooks/figures/kedro_pipeline.png)

### Parameter Configuration in Kedro Viz

Kedro Viz allows users to inspect the parameters, inputs and outputs of individual nodes. The following visualization demonstrates how the Random Forest node receives its hyperparameters from `parameters_modeling.yml`.

![Kedro Parameter Configuration](notebooks/figures/kedro_parameters.png)

## Key Insights for Stakeholders

- High accuracy does not necessarily indicate good model performance, particularly when dealing with imbalanced datasets.
- False negatives represent potential cybersecurity threats, as phishing emails remain undetected.
- False positives may interrupt legitimate communication and increase operational workload.
- Random Forest provides a promising starting point but requires further improvement before being considered suitable for real-world deployment.



## Limitations and Future Improvements

- **Class imbalance:** Only 1.32% of emails are phishing.
  Explore resampling techniques or collect additional phishing samples.
- **Classification threshold:** Improve recall while controlling
  false positives.
- **Hyperparameter tuning:** Explore alternative model configurations.
- **Feature engineering:** Investigate additional predictive features.
- **Duplicate feature combinations:** Assess their impact on
  evaluation reliability.
- **Generalizability:** Evaluate performance on independent datasets.