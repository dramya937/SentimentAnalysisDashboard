"""Rule-based sentiment analyzer suitable for a lightweight demo.
Classifies text as 'positive', 'negative', or 'neutral' using keyword scoring.
"""
import re

POSITIVE_WORDS = {'good','great','excellent','love','loved','awesome','fantastic','happy','satisfied','nice','pleased','amazing','best'}
NEGATIVE_WORDS = {'bad','terrible','awful','hate','hated','poor','disappointed','angry','sad','worst','problem','issue','annoying'}

def tokenize(text):
    if not text:
        return []
    # basic tokenization, lowercase, remove non-word
    return re.findall(r"\w+", text.lower())

def score_sentiment(text):
    tokens = tokenize(text)
    pos = sum(1 for t in tokens if t in POSITIVE_WORDS)
    neg = sum(1 for t in tokens if t in NEGATIVE_WORDS)
    if pos > neg:
        return 'positive', pos - neg
    if neg > pos:
        return 'negative', neg - pos
    # neutral if equal or zero counts
    return 'neutral', 0

def analyze_record(record, text_field='review'):
    text = record.get(text_field, '') if isinstance(record, dict) else str(record)
    label, score = score_sentiment(text)
    out = dict(record)
    out.update({'sentiment': label, 'sentiment_score': score})
    return out

if __name__ == '__main__':
    sample = {'id': '1', 'user': 'alice', 'review': 'I love this product, it is fantastic!'}
    print(analyze_record(sample))
