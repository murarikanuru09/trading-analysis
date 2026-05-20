import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# ── Load Data ──────────────────────────────────────────
traders = pd.read_csv("historical_data.csv")
sentiment = pd.read_csv("fear_greed_index.csv")

# ── Clean & Prepare ────────────────────────────────────
traders.columns = traders.columns.str.strip()
sentiment.columns = sentiment.columns.str.strip()

traders['date'] = pd.to_datetime(traders['Timestamp IST'],format='mixed',dayfirst=True).dt.date
sentiment['date'] = pd.to_datetime(sentiment['date']).dt.date

# ── Merge ──────────────────────────────────────────────
merged = pd.merge(traders, sentiment[['date','classification']], on='date', how='left')
print("Merged shape:", merged.shape)
print("Sentiment distribution:\n", merged['classification'].value_counts())

# ── PnL by Sentiment ───────────────────────────────────
pnl = merged.groupby('classification')['Closed PnL'].agg(['mean','sum','count'])
print("\nPnL by Sentiment:\n", pnl)

# ── Win Rate by Sentiment ──────────────────────────────
merged['is_win'] = merged['Closed PnL'] > 0
winrate = merged.groupby('classification')['is_win'].mean() * 100
print("\nWin Rate % by Sentiment:\n", winrate)

# ── Side (Long/Short) by Sentiment ────────────────────
side = merged.groupby(['classification','Side']).size().unstack(fill_value=0)
print("\nLong/Short by Sentiment:\n", side)

# ── Top 10 Traders by PnL ──────────────────────────────
top_traders = merged.groupby('Account')['Closed PnL'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Traders:\n", top_traders)

# ── Plot 1: Avg PnL by Sentiment ───────────────────────
plt.figure(figsize=(8,5))
pnl['mean'].plot(kind='bar', color=['red','green','orange','blue'])
plt.title('Average PnL by Market Sentiment')
plt.ylabel('Average Closed PnL (USD)')
plt.xlabel('Sentiment')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plot1_pnl_sentiment.png')
print("\nSaved plot1_pnl_sentiment.png")

# ── Plot 2: Win Rate by Sentiment ──────────────────────
plt.figure(figsize=(8,5))
winrate.plot(kind='bar', color=['red','green','orange','blue'])
plt.title('Win Rate % by Market Sentiment')
plt.ylabel('Win Rate %')
plt.xlabel('Sentiment')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plot2_winrate_sentiment.png')
print("Saved plot2_winrate_sentiment.png")

# ── Plot 3: Long vs Short by Sentiment ─────────────────
plt.figure(figsize=(8,5))
side.plot(kind='bar')
plt.title('Long vs Short Trades by Sentiment')
plt.ylabel('Number of Trades')
plt.xlabel('Sentiment')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plot3_side_sentiment.png')
print("Saved plot3_side_sentiment.png")

print("\nAll done!")