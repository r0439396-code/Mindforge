class AnalyzerModel:
    def __init__(self):
        self.positive_words = ['good', 'great', 'awesome', 'amazing', 'love', 'excellent']
        self.negative_words = ['bad', 'terrible', 'hate', 'awful', 'poor', 'worst']
    
    def analyze_sentiment(self, text):
        text_lower = text.lower()
        
        pos_count = sum(1 for word in self.positive_words if word in text_lower)
        neg_count = sum(1 for word in self.negative_words if word in text_lower)
        
        if pos_count > neg_count:
            sentiment = 'positive'
            score = 0.8
        elif neg_count > pos_count:
            sentiment = 'negative'
            score = 0.2
        else:
            sentiment = 'neutral'
            score = 0.5
        
        return {
            'sentiment': sentiment,
            'confidence': score
        }