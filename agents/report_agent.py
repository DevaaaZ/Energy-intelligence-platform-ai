class ReportAgent:
    """Formats analysis outputs into natural language summaries."""
    def __init__(self):
        pass

    def format_peak(self, peak_info):
        if not peak_info:
            return 'No demand data available.'
        return f"Peak demand observed on {peak_info['date']} in {peak_info['region']} with {peak_info['demand_mw']} MW."

    def format_outage_summary(self, outage_summary):
        if not outage_summary:
            return 'No outages recorded.'
        lines = []
        for region, info in outage_summary.items():
            lines.append(f"{region}: {info['outage_count']} outages, {info['outage_hours']} hrs.")
        return ' '.join(lines)
