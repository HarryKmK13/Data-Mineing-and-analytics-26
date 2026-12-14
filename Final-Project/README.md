# DATA 144 final project

This project analyzes Bay Area mortgage applications using Home Mortgage Disclosure Act (HMDA) data from 2020–2024. It compares logistic regression and random forest models and examines differences in approval rates and false negative rates across racial groups.

## Explore the analysis

1. Start with [data preparation](clean_data_fixed.ipynb) and the datasets in `Clean Data/`.
2. Review [logistic regression](Logistic%20Regression/Logistic%20Regression.ipynb) and [random forest modeling](Random%20Forest%20Modeling/Random_Forest_Modeling.ipynb).
3. Explore [model performance and robustness](Model%20Performance%20%26%20Robustness/) and [racial disparity analysis](racial_disparity_analysis/). Both folders include saved results and figures.

## Restore the datasets

The raw and cleaned HMDA datasets are compressed for GitHub. Larger archives are split into numbered parts. From this directory on macOS or Linux, run the following command once to restore all 12 CSVs in place.

```sh
bash restore_data.sh
```

The script keeps the archives and skips existing CSVs. Check the data paths in each notebook before running it in your own environment.
