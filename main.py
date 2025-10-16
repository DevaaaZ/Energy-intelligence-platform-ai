from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from agents.report_agent import ReportAgent

def cli_demo():
    da = DataAgent()
    an = AnalysisAgent()
    rp = ReportAgent()

    df_demand = da.load_demand()
    df_outages = da.load_outages()

    peak = an.peak_demand(df_demand)
    print('--- CLI Demo ---')
    print(rp.format_peak(peak))
    print()
    print('Outage summary:')
    print(rp.format_outage_summary(an.summarize_outages_by_region(df_outages)))

if __name__ == '__main__':
    cli_demo()
