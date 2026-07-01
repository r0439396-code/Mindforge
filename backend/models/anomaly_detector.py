from sklearn.ensemble import IsolationForest
import numpy as np

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1)
        self._train_dummy()
    
    def _train_dummy(self):
        X = np.random.normal(0, 1, (100, 2))
        self.model.fit(X)
    
    def detect(self, features):
        try:
            X = np.array([features])
            anomaly_score = self.model.decision_function(X)[0]
            is_anomaly = self.model.predict(X)[0] == -1
            
            return {
                'is_anomaly': bool(is_anomaly),
                'score': float(anomaly_score),
                'severity': 'high' if is_anomaly else 'low'
            }
        except:
            return {
                'is_anomaly': False,
                'score': 0.0,
                'severity': 'low'
            }