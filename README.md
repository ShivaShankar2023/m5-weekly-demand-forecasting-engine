# m5-weekly-demand-forecasting-engine

### virtual environment set up:
- install virtual environment using conda -->  **conda create -p .venv**
- activate the venv using --> **conda activate .venv/**
- once it is activated install requirements using --> **pip install -r requirements.txt**

### extract sample data of 200 series for the project
- read the complete data use evualation file for sales and melt the data.
- map the days column with d column from calendar data and get the date column
- once we have unique_id(product*customer), date, sales. we can aggregate the data to week level.
- Once we have weekly sales data apply Syntetos Boylan demand classfication and pick top 50 ids based on sales.
- save the sample data for the project development.


## Project Organization

```
├── LICENSE            <- Open-source license if one is chosen
├── Makefile           <- Makefile with convenience commands like `make data` or `make train`
├── README.md          <- The top-level README for developers using this project.
├── data
│   ├── interim        <- Intermediate data that has been transformed.
│   ├── processed      <- The final, canonical data sets for modeling and repoting.
│   └── raw            <- The original, immutable data dump.
│
├── docs               <- A default mkdocs project; see www.mkdocs.org for details
││
├── notebooks          <- Jupyter notebooks. Naming convention is a number (for ordering),
│                         the creator's initials, and a short `-` delimited description, e.g.
│                         `01-ss-initial-data-exploration`.
│
├── pyproject.toml     <- Project configuration file with package metadata for 
│                         src and configuration for tools like black
│
├── references         <- Data dictionaries, manuals, and all other explanatory materials.
│
├── reports            <- Generated analysis as HTML, PDF, LaTeX, powerbi files etc.
│   └── figures        <- Generated graphics and figures to be used in reporting
│
├── requirements.txt   <- The requirements file for reproducing the analysis environment, e.g.
│                         generated with `pip freeze > requirements.txt`
│
├── setup.cfg          <- Configuration file for flake8
│
└── src   <- Source code for use in this project.
    │
    ├── __init__.py             <- Makes src a Python module
    │
    ├── config.py               <- Store useful variables and configuration
    │
    |── components
    |       |
    |       |── data_preprocessor.py
    |       |
    |       |── model_builder.py
    |       |
    |       |── validator.py
    |
    |
```

--------

