"""Simulate AWS Kinesis Firehose: read sample CSV and yield records as if streaming."""
import csv
import time
from pathlib import Path

def stream_reviews(csv_path, delay=0.0):
    """Yield each review row as a dict. delay seconds between yields (0 for fast demo)."""
    csv_path = Path(csv_path)
    with csv_path.open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # simulate streaming arrival
            if delay:
                time.sleep(delay)
            yield row

if __name__ == '__main__':
    for r in stream_reviews('../data/sample_reviews.csv'):
        print(r)
