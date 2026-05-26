# Pay Equity and Talent Attrition Risk

This project creates a 3D interactive scatter plot to analyze pay equity and talent attrition risk using realistic dummy HR data for 100 employees.

## Overview

The visualization compares three employee variables at the same time:

- **X-axis:** Seniority in the company, from 1 to 20 years.
- **Y-axis:** Job hierarchy or complexity level, from 1 to 10.
- **Z-axis:** Annual salary in USD.

The chart also uses a color gradient to highlight employees with higher potential flight risk. In this scenario, flight risk is higher for employees with high seniority and high hierarchy who receive a disproportionately low salary compared with their expected peer salary.

## Files

- `pay_equity_attrition_risk_3d.ipynb`: Jupyter Notebook version.
- `pay_equity_attrition_risk_3d.py`: Python script version.
- `.gitignore`: Ignores generated Python cache files.

## Requirements

The code uses only:

- `pandas`
- `numpy`
- `plotly.express`

## How To Run

Open the notebook in Jupyter and run the cell:

```bash
jupyter notebook pay_equity_attrition_risk_3d.ipynb
```

Or run the Python script:

```bash
python3 pay_equity_attrition_risk_3d.py
```

The script ends with:

```python
fig.show()
```

so the Plotly chart renders interactively.

## Interpretation

Each point represents one employee.

- Employees with high seniority and high hierarchy should generally appear with higher salaries.
- Employees in that same seniority and hierarchy range but with lower salaries are highlighted with higher flight risk.
- Salary outliers are marked separately to make unusual compensation patterns easier to detect.

This type of visualization can help HR and compensation teams identify employees who may need a pay equity review or retention discussion.
