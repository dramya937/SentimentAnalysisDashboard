"""Orchestrator for offline demo:
1. Streams sample reviews (app.data_stream)
2. Runs rule-based sentiment (app.sentiment_model)
3. Saves analyzed CSV (data/analyzed_sentiment.csv)
4. Produces plots (app.visualize_dashboard) saved to outputs/
"""
import csv
from pathlib import Path
from app.data_stream import stream_reviews
from app.sentiment_model import analyze_record
import pandas as pd
from app.visualize_dashboard import plot_sentiment_counts, plot_sentiment_over_time

ROOT = Path(__file__).parent
DATA = ROOT / 'data'
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)

def run_pipeline():
    input_csv = DATA / 'sample_reviews.csv'
    output_csv = DATA / 'analyzed_sentiment.csv'
    # stream and analyze
    rows = []
    for rec in stream_reviews(input_csv, delay=0.0):
        analyzed = analyze_record(rec, text_field='review')
        rows.append(analyzed)
    # write to output CSV
    if rows:
        keys = list(rows[0].keys())
        with output_csv.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(rows)
    # create visualizations
    df = pd.read_csv(output_csv)
    c1 = plot_sentiment_counts(df, out_dir=OUT)
    c2 = plot_sentiment_over_time(df, out_dir=OUT, time_col='timestamp')
    print('Saved analyzed CSV to', output_csv)
    print('Saved plots to', OUT)
    if c2:
        print('Created', c1, 'and', c2)
    else:
        print('Created', c1)

if __name__ == '__main__':
    run_pipeline()
