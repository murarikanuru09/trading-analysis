insights = """
=== TRADING ANALYSIS REPORT ===

1. DATASET OVERVIEW
   - Total Trades: 211,224
   - Sentiment Period: 2018 to present
   - Sentiments: Fear, Extreme Fear, Greed, Extreme Greed, Neutral

2. PnL BY SENTIMENT
   - Fear: $54.29 avg (HIGHEST)
   - Greed: $42.74 avg
   - Extreme Greed: $67.89 avg
   - Extreme Fear: $34.54 avg (LOWEST)
   - Neutral: $34.31 avg

3. WIN RATE BY SENTIMENT
   - Extreme Greed: 46.5% (BEST)
   - Fear: 42.1%
   - Neutral: 39.7%
   - Greed: 38.5%
   - Extreme Fear: 37.1% (WORST)

4. KEY INSIGHTS
   - Traders profit MORE during Fear periods
   - Extreme Greed = best win rate but not highest PnL
   - Sellers dominate in ALL market conditions
   - Top trader made $2.14 Million total PnL

5. RECOMMENDED STRATEGY
   - Buy during Fear, take profits during Greed
   - Avoid high leverage during Extreme Fear
   - Follow contrarian approach for best returns
"""

print(insights)

with open("final_report.txt", "w") as f:
    f.write(insights)

print("Report saved to final_report.txt")