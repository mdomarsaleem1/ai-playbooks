"""Builds one sample of each exhibit type into style/samples/. Fictional figures only."""
import os
from exhibits import bar, waterfall, table
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples")
os.makedirs(OUT, exist_ok=True)
SRC = "Source: fictional example for the AI Playbooks style guide."
bar(["Loyalty campaigns", "Dynamic pricing", "Returns prediction", "Store staffing"], [20, 12, 6, 2], 0,
    "Loyalty campaigns return the most per build dollar", "P&L Leverage, annual benefit divided by build and run cost",
    SRC, fmt=lambda v: f"{v:.0f}x", path=os.path.join(OUT, "sample-bar.png"))
waterfall([("Baseline", 80), ("Better targeting", 9), ("Channel mix", 4), ("Offer fatigue", -3), ("Plan", 0)],
    "Targeting adds most of the gain, and offer fatigue takes some back", "Buyers per campaign, thousands",
    SRC, path=os.path.join(OUT, "sample-waterfall.png"))
table(["Initiative", "P&L node", "Leverage", "Status"],
      [["Loyalty propensity", "Acquisition", "20x", "Funded"], ["Elasticity model", "Pricing", "12x", "Funded"],
       ["Returns prediction", "Risk cost", "6x", "Review"], ["Stylist assist", "Cross-sell", "0.3x", "Last-mile review"]],
      "Two of four initiatives clear the 10x funding bar", "Portfolio of fictional retail initiatives", SRC,
      path=os.path.join(OUT, "sample-table.png"))
table(["Dimension", "Grade", "Why"],
      [["Usable money", "B", "Six months of costs reachable within days"], ["Growth", "A", "Organic growth above benchmark"],
       ["Concentration", "C", "One holding is 30% of assets"], ["Protection", "D", "No disability cover in place"]],
      "The household is strong on growth and weakest on protection", "Scorecard, fictional household", SRC,
      grade_col=1, path=os.path.join(OUT, "sample-scorecard.png"))
print("samples written")
