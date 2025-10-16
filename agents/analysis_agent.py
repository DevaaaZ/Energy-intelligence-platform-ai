import pandas as pd

class AnalysisAgent:
    """Performs analyses on demand and outage data."""
    def __init__(self):
        pass

    def peak_demand(self, df_demand, region=None):
        df = df_demand.copy()
        if region:
            df = df[df['region'].str.lower() == region.lower()]
        idx = df['demand_mw'].idxmax()
        if pd.isna(idx):
            return None
        row = df.loc[idx]
        return {'date': row['date'].date().isoformat(), 'region': row['region'], 'demand_mw': int(row['demand_mw'])}

    def summarize_outages_by_region(self, df_outages):
        grouped = df_outages.groupby('region')['outage_hours'].agg(['count','sum']).reset_index()
        result = {}
        for _, r in grouped.iterrows():
            result[r['region']] = {'outage_count': int(r['count']), 'outage_hours': float(r['sum'])}
        return result
