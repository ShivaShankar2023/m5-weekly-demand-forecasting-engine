from pathlib import Path


m5_config = {
        'id_col':"unique_id",
        'time_col':"ds",
        'target_col': "y",
        }


# Paths
PROJ_ROOT = Path(__file__).resolve().parents[1]

#---------------Data DIR----------------------
DATA_DIR = PROJ_ROOT/"data"
#--------------MMODELS DIR-------------------
MODELS_DIR = PROJ_ROOT/"models"

#------------------data paths----------
raw_paths = {
    "sales" : DATA_DIR/"raw"/"sales_train_evaluation.csv",
    "calendar" :  DATA_DIR/"raw"/"calendar.csv",
    "sell_prices" :  DATA_DIR/"raw"/"sell_prices.csv",
}

processed_paths = {
    "sales_subset" : DATA_DIR/"processed"/"m5_sales_subset.csv",
    "processed_sales" :  DATA_DIR/"processed"/"processed_sales.csv",
}

