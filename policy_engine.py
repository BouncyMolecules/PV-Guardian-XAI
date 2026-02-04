import yaml
from typing import Dict, Any

class SimplePolicyEngine:
    def __init__(self, policy_file="policies.yaml"):
        self.policies = self.load_policies(policy_file)
    
    def load_policies(self, filepath):
        # Default policies
        default_policies = {
            'policies': [
                {
                    'id': 'high_risk_social',
                    'name': 'Mandatory Review for Social Media',
                    'condition': "data['source_channel'] == 'social_media'",
                    'action': 'mandatory_review',
                    'risk_level': 'high'
                },
                {
                    'id': 'low_confidence_review',
                    'name': 'Review Low Confidence Predictions',
                    'condition': "data.get('confidence', 0) < 0.7",
                    'action': 'recommend_review',
                    'risk_level': 'medium'
                }
            ]
        }
        
        try:
            with open(filepath, 'r') as f:
                return yaml.safe_load(f)
        except:
            return default_policies
    
    def evaluate(self, decision_data: Dict[str, Any]) -> list:
        """Evaluate policies against decision data"""
        triggered = []
        
        for policy in self.policies.get('policies', []):
            try:
                # Simple eval - in production, use a safer evaluator
                if eval(policy['condition'], {}, {'data': decision_data}):
                    triggered.append(policy)
            except:
                continue
        
        return triggered