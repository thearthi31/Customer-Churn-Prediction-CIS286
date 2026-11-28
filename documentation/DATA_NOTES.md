# Data preparation notes

- `Churn Label` is the binary target.
- `Customer ID` is excluded as an identifier.
- `Customer Status`, `Churn Score`, `Churn Category`, and `Churn Reason` are excluded from predictors to avoid target leakage.
- Blank Offer and Internet Type values are imputed within the training pipeline using the most frequent category. Check dataset definitions before interpreting blanks in dashboard visuals.
- Churn Category and Churn Reason are descriptive outcome fields, not predictors.

## Note on `Satisfaction Score`
`Satisfaction Score` is still used as a predictor in the default run, but it behaves almost like the target in this dataset: customers scoring 1 or 2 all churned, and customers scoring 4 or 5 all stayed. It looks like a post-outcome survey field, so it likely inflates the model metrics. Run `python main.py --exclude-satisfaction` for a more realistic estimate (see README for both sets of results).
