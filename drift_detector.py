from collections import deque
from datetime import datetime, timedelta
import statistics

class SimpleDriftDetector:
    def __init__(self, window_size=100):
        self.confidence_history = deque(maxlen=window_size)
        self.prediction_history = deque(maxlen=window_size)
    
    def add_decision(self, confidence: float, prediction: str):
        self.confidence_history.append(confidence)
        self.prediction_history.append(prediction)
    
    def check_drift(self):
        if len(self.confidence_history) < 20:
            return None
        
        # Simple drift: if average confidence drops significantly
        recent = list(self.confidence_history)[-10:]
        older = list(self.confidence_history)[-20:-10]
        
        if len(recent) < 5 or len(older) < 5:
            return None
        
        recent_avg = statistics.mean(recent)
        older_avg = statistics.mean(older)
        
        if older_avg > 0 and (recent_avg / older_avg) < 0.8:
            return {
                'alert': 'confidence_drift',
                'severity': 'medium',
                'message': f'Average confidence dropped from {older_avg:.3f} to {recent_avg:.3f}',
                'timestamp': datetime.utcnow().isoformat()
            }
        
        return None