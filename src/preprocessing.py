
import numpy as np
import pandas as pd
from pathlib import Path
from tqdm_joblib import tqdm_joblib
from joblib import Parallel,delayed
import warnings
warnings.filterwarnings('ignore')
from src.config import m5_config

class Preprocessor:
    """class to processing the modelling data.

    ----> Removes the initial zero weeks.
    ----> Treats outliers.

    ---------------
    parameters:
    --------------
    df : pandas.DataFrame ---> sales data

    ------------
    returns:
    ------------
    df : pandas.DataFrame ----> processed sales data
    """

    def __init__(
        self,
        config: dict = m5_config,
        std_multiplier: float = 2.0,
        n_jobs: int = -1,
    ):
        self.id_col = m5_config['id_col']
        self.time_col = m5_config['time_col']
        self.target_col = m5_config['target_col']
        self.std_multiplier = std_multiplier
        self.n_jobs = n_jobs

    @staticmethod
    def remove_initial_zero_weeks(series_df: pd.DataFrame, time_col: str, target_col: str) -> pd.DataFrame:
        ordered = series_df.sort_values(time_col).copy()
        has_sales = ordered[target_col].gt(0)

        if not has_sales.any():
            return ordered.iloc[0:0]

        first_active_idx = int(has_sales.to_numpy().argmax())
        return ordered.iloc[first_active_idx:].reset_index(drop=True)

    @staticmethod
    def cap_upper_outliers(series_df: pd.DataFrame, target_col: str, std_multiplier: float = 2.0) -> pd.DataFrame:
        if series_df.empty:
            return series_df.copy()

        capped = series_df.copy()
        p95 = capped[target_col].quantile(0.95)
        std_val = capped[target_col].std()

        if pd.notna(p95) and pd.notna(std_val):
            upper_cap = p95 + std_multiplier * std_val
            capped[f'raw_sales'] = capped[target_col]
            capped[target_col] = capped[target_col].clip(upper=upper_cap)

        return capped

    def _preprocess_one_series(self, series_df: pd.DataFrame) -> pd.DataFrame:
        trimmed = self.remove_initial_zero_weeks(series_df, self.time_col, self.target_col)
        smooth_sales = self.cap_upper_outliers(trimmed, self.target_col, self.std_multiplier)
        return smooth_sales

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """can be used for entire data for parallel computation."""

        groups = list(df.groupby(self.id_col, sort=False))
        if not groups:
            return df.iloc[0:0].copy()

        with tqdm_joblib(desc="Preprocessing series", total=len(groups)):
            processed = Parallel(n_jobs=self.n_jobs)(
                delayed(self._preprocess_one_series)(group_df)
                for _, group_df in groups
            )

        non_empty = [g for g in processed if not g.empty]
        return pd.concat(non_empty, ignore_index=True) if non_empty else df.iloc[0:0].copy()


class Segmentation:
    def __init__(self,df,m5_config):
        self.df = df
        self.id_col = m5_config['id_col']
        self.time_col = m5_config['time_col']
        self.target_col = m5_config['target_col']

    def compute_segment(self):

        temp = self.df.copy()

        #series statistics
        series_stats = (temp
                        .groupby([self.id_col])[self.target_col]
                        .agg(
                            total_periods='count',
                            total_sales='sum'
                        )
                    )

        #positive stats
        positive_sales = temp.loc[temp[self.target_col] > 0]
        positive_stats = positive_sales.groupby(self.id_col)[self.target_col]\
                                                                .agg(nonzero_periods='count',
                                                                    mean_demand='mean',
                                                                    std_demand='std')

        demand_profile = series_stats.join(positive_stats)

        demand_profile['ADI'] = (demand_profile['total_periods'] / demand_profile['nonzero_periods'])

        demand_profile['CV2'] = (demand_profile['std_demand'] / demand_profile['mean_demand']) ** 2

        conditions = [
            (demand_profile['ADI'] < 1.32) &
            (demand_profile['CV2'] < 0.49),

            (demand_profile['ADI'] < 1.32) &
            (demand_profile['CV2'] >= 0.49),

            (demand_profile['ADI'] >= 1.32) &
            (demand_profile['CV2'] < 0.49),

            (demand_profile['ADI'] >= 1.32) &
            (demand_profile['CV2'] >= 0.49)
        ]

        categories = [
            'stable',
            'erratic',
            'intermittent',
            'lumpy'
        ]

        demand_profile['demand_pattern'] = np.select(
            conditions,
            categories,
            default='zero_demand'
        )

        return demand_profile




                
                

