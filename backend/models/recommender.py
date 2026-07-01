class RecommenderModel:
    def __init__(self):
        self.recommendations = {
            '1': ['Product A', 'Product B', 'Product C'],
            '2': ['Service X', 'Service Y', 'Service Z']
        }
    
    def get_recommendations(self, user_id, preferences):
        user_recommendations = self.recommendations.get(str(user_id), [])
        
        return {
            'items': user_recommendations,
            'count': len(user_recommendations),
            'score': 0.85
        }