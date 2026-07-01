import numpy as np

class ForecasterModel:
    def __init__(self):
        pass
    
    def forecast(self, time_series, steps):
        if len(time_series) < 2:
            return [0] * steps
        
        forecasts = []
        data = list(time_series)
        
        for _ in range(steps):
            avg = np.mean(data[-3:]) if len(data) >= 3 else np.mean(data)
            forecasts.append(float(avg))
            data.append(avg)
        
        return forecasts