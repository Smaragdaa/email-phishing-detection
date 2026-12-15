# email-phishing-detection
Email Phishing Detection – Data Science Fundamentals Final Project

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


## Data Exploration and Preprocessing

**Files and folders:**
- EDA Notebook: `notebooks/01_eda.ipynb`
- Data Processing Pipeline: `src/email_phishing_detection/pipelines/data_processing/`
- Data Catalog: `conf/base/catalog.yml`

**Data Exploration**

The EDA was completed in `01_eda.ipynb`. We explored the dataset, checked missing values and duplicates, examined the class distribution and created visualizations for the main features. The dataset contains 524,846 emails and 9 columns. We found that 98.68% of the emails are safe and only 1.32% are phishing. The features also contain some very large values and none of them has a strong individual correlation with the target label. We decided to keep the duplicate rows because different emails can have the same feature values.

**Data Preprocessing**

We created the `data_processing` Kedro pipeline. It contains a preprocessing node in `nodes.py`, which removes rows with missing values and keeps only valid labels (0 for safe emails and 1 for phishing emails). The pipeline is defined in `pipeline.py` and uses the raw dataset registered in `catalog.yml` to create the processed dataset.