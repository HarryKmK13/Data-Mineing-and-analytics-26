# DATA 144 final project

This project analyzes Bay Area mortgage applications using Home Mortgage Disclosure Act (HMDA) data from 2020–2024. It compares logistic regression and random forest models and examines differences in approval rates and false negative rates across racial groups.

## Explore the analysis

1. Start with [data preparation](clean_data_fixed.ipynb) and the datasets in `Clean Data/`.
2. Review [logistic regression](Logistic%20Regression/Logistic%20Regression.ipynb) and [random forest modeling](Random%20Forest%20Modeling/Random_Forest_Modeling.ipynb).
3. Explore [model performance and robustness](Model%20Performance%20%26%20Robustness/) and [racial disparity analysis](racial_disparity_analysis/). Both folders include saved results and figures.

## Run locally

Clone the full repository so the notebooks can access the datasets, saved predictions and result tables. No Google account, Drive mount or manual data upload is needed. With Python 3.11 or 3.12 on macOS or Linux, run

```sh
git clone https://github.com/HarryKmK13/Data-Mineing-and-analytics-26.git
cd Data-Mineing-and-analytics-26/Final-Project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab
```

Run each notebook from the first cell. The notebooks locate the project from the repository root or a project subdirectory and automatically extract required CSVs. To unpack all 12 datasets, run `python restore_data.py`. Existing CSVs are skipped.

The main analysis uses the 2024 three-county sample. Earlier years are included for reference. To reproduce the workflow, run data preparation, both models, performance evaluation, disparity analysis and finally disparity visualization. Use the random forest file with the `.ipynb` extension. Rerunning analysis may replace saved outputs in the local checkout.
