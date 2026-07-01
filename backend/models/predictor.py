from sklearn.linear_model import LinearRegression
import numpy as np

class PredictorModel:
    def __init__(self):
        self.model = LinearRegression()
        self._train_dummy()
    
    def _train_dummy(self):
        X = np.array([[1, 2], [2, 3], [3, 4], [4, 5]])
        y = np.array([3, 5, 7, 9])
        self.model.fit(X, y)
    
    def predict(self, features):
        try:
            X = np.array([features])
            prediction = self.model.predict(X)[0]
            return float(prediction)
        except:
            return 0.0