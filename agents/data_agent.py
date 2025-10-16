import pandas as pd
from pathlib import Path

class DataAgent:
    """Responsible for loading and providing dataframes."""
    def __init__(self, data_dir='data'):
        self.data_dir = Path(data_dir)

    def load_demand(self, fname='sample_demand.csv'):
        return pd.read_csv(self.data_dir / fname, parse_dates=['date'])

    def load_outages(self, fname='sample_outages.csv'):
        return pd.read_csv(self.data_dir / fname, parse_dates=['date'])
