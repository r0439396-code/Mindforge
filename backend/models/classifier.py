from sklearn.naive_bayes import GaussianNB
import numpy as np

class ClassifierModel:
    def __init__(self):
        self.model = GaussianNB()
        self.is_trained = False
    
    def classify(self, text):
        text_length = len(text)
        
        if text_length < 10:
            return 'short'
        elif text_length < 50:
            return 'medium'
        else:
            return 'long'