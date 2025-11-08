import re
from statistics import mean

# Small sets of positive and negative words for simple sentiment checking
POSITIVE_WORDS = {"good", "great", "thanks", "thank", "happy", "resolved", "yes", "okay", "ok", "perfect"}
NEGATIVE_WORDS = {"not", "problem", "issue", "angry", "bad", "no", "wrong", "sorry"}

# Common fallback phrases used by AI when it doesn't know the answer
FALLBACK_PHRASES = ["i don't know", "i'm not sure", "cannot help", "sorry, i don't"]


def simple_sentiment(text):
    """Tiny helper to measure if a text feels positive, negative, or neutral."""
    t = re.sub(r"[^a-zA-Z\\s]", "", text.lower())
    tokens = t.split()
    score = 0
    for w in tokens:
        if w in POSITIVE_WORDS:
            score += 1
        if w in NEGATIVE_WORDS:
            score -= 1
    if score > 0:
        return 'positive'
    if score < 0:
        return 'negative'
    return 'neutral'


def compute_scores(messages):
    """
    Takes a list of messages like:
    [{'sender': 'user', 'message': 'Hi'}, {'sender': 'ai', 'message': 'Hello!'}]
    and returns a dictionary of analysis scores.
    """

    # Separate user and AI messages
    user_messages = [m for m in messages if m['sender'].lower() == 'user']
    ai_messages = [m for m in messages if m['sender'].lower() == 'ai']

    ai_texts = [m.get('message') or m.get('text', '') for m in ai_messages]
    user_texts = [m.get('message') or m.get('text', '') for m in user_messages]

    # 1️⃣ Clarity: average number of words per AI message (0-1 normalized)
    if ai_texts:
        clarity_score = mean([len(t.split()) for t in ai_texts]) / 20.0
        clarity_score = min(1.0, clarity_score)
    else:
        clarity_score = 0.0

    # 2️⃣ Relevance: overlap of words between user and AI messages
    user_tokens = set(" ".join(user_texts).lower().split())
    ai_tokens = set(" ".join(ai_texts).lower().split())
    if user_tokens or ai_tokens:
        relevance_score = len(user_tokens.intersection(ai_tokens)) / len(user_tokens.union(ai_tokens))
    else:
        relevance_score = 0.0

    # 3️⃣ Accuracy: penalize fallback phrases
    ai_text_join = " ".join(ai_texts).lower()
    fallback_count = sum(ai_text_join.count(fp) for fp in FALLBACK_PHRASES)
    accuracy_score = max(0.0, 1.0 - 0.4 * fallback_count)

    # 4️⃣ Completeness: check for resolution phrases
    resolution_phrases = ["shipped", "resolved", "done", "completed", "delivered"]
    resolved = any(p in ai_text_join for p in resolution_phrases)
    completeness_score = 1.0 if resolved else 0.3

    # 5️⃣ Sentiment: majority sentiment from user messages
    user_sentiments = [simple_sentiment(m.get('message') or m.get('text', '')) for m in user_messages]
    if user_sentiments:
        sentiment = max(set(user_sentiments), key=user_sentiments.count)
    else:
        sentiment = 'neutral'

    # 6️⃣ Empathy: look for “sorry”, “understand”, “apologize”, “empath” in AI messages
    empathy_keywords = ["sorry", "apologize", "understand", "empath"]
    empathy_score = 1.0 if any(k in ai_text_join for k in empathy_keywords) else 0.0

    # 7️⃣ Response Time (mocked since no timestamps)
    response_time_avg = 2.0  # seconds — just a constant for now

    # 8️⃣ Escalation: triggered if fallback or negative sentiment
    escalation = fallback_count > 0 or sentiment == 'negative'

    # Weighted overall score
    weights = {
        'clarity': 0.15,
        'relevance': 0.15,
        'accuracy': 0.15,
        'completeness': 0.15,
        'empathy': 0.1,
        'sentiment': 0.1,
        'response_time': 0.05,
        'fallback': 0.15
    }

    sentiment_map = {'positive': 1.0, 'neutral': 0.6, 'negative': 0.0}

    overall_score = (
        clarity_score * weights['clarity'] +
        relevance_score * weights['relevance'] +
        accuracy_score * weights['accuracy'] +
        completeness_score * weights['completeness'] +
        empathy_score * weights['empathy'] +
        sentiment_map.get(sentiment, 0.6) * weights['sentiment'] +
        max(0, 1.0 - response_time_avg / 10.0) * weights['response_time'] +
        max(0.0, 1.0 - 0.3 * fallback_count) * weights['fallback']
    )

    # Return all results
    return {
        'clarity_score': round(clarity_score, 3),
        'relevance_score': round(relevance_score, 3),
        'accuracy_score': round(accuracy_score, 3),
        'completeness_score': round(completeness_score, 3),
        'sentiment': sentiment,
        'empathy_score': round(empathy_score, 3),
        'response_time_avg': response_time_avg,
        'resolution': resolved,
        'escalation': escalation,
        'fallback_count': fallback_count,
        'overall_score': round(overall_score, 3),
    }
