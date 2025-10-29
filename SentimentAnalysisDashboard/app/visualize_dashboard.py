"""Generate simple visualizations (matplotlib) to simulate QuickSight dashboards.
Produces:
  - sentiment_counts.png
  - sentiment_over_time.png (if timestamp present)
"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def plot_sentiment_counts(df, out_dir='..'):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    counts = df['sentiment'].value_counts().reindex(['positive','neutral','negative']).fillna(0)
    plt.figure(figsize=(6,4))
    counts.plot(kind='bar')
    plt.title('Sentiment Distribution')
    plt.xlabel('Sentiment')
    plt.ylabel('Count')
    plt.tight_layout()
    out_file = out_dir / 'sentiment_counts.png'
    plt.savefig(out_file)
    plt.close()
    return out_file

def plot_sentiment_over_time(df, out_dir='..', time_col='timestamp'):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    if time_col not in df.columns:
        return None
    df2 = df.copy()
    df2[time_col] = pd.to_datetime(df2[time_col], errors='coerce')
    df2 = df2.dropna(subset=[time_col])
    if df2.empty:
        return None
    df2['date'] = df2[time_col].dt.date
    pivot = df2.groupby(['date','sentiment']).size().unstack(fill_value=0)
    plt.figure(figsize=(8,4))
    pivot.plot(kind='line', marker='o')
    plt.title('Sentiment Over Time')
    plt.xlabel('Date')
    plt.ylabel('Count')
    plt.tight_layout()
    out_file = out_dir / 'sentiment_over_time.png'
    plt.savefig(out_file)
    plt.close()
    return out_file

if __name__ == '__main__':
    df = pd.read_csv('../data/analyzed_sentiment.csv')
    print('Plotting...') 
    print(plot_sentiment_counts(df, out_dir='../outputs'))
