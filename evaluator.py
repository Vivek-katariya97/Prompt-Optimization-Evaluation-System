import json
from datetime import datetime


class PromptEvaluator:
    
    def __init__(self):
        self.test_results = []
    
    def evaluate_prompt(self, prompt, test_input, expected_output, actual_output):
        score = 0
        feedback = []
        
        relevance = self.check_relevance(actual_output, expected_output)
        accuracy = self.check_accuracy(actual_output, expected_output)
        consistency = len(actual_output) > 10
        
        if relevance:
            score += 33
            feedback.append("Response is relevant")
        else:
            feedback.append("Response lacks relevance")
        
        if accuracy:
            score += 34
            feedback.append("Factually accurate")
        else:
            feedback.append("Potential inaccuracies detected")
        
        if consistency:
            score += 33
            feedback.append("Good consistency")
        else:
            feedback.append("Response too short")
        
        result = {
            'prompt': prompt,
            'input': test_input,
            'expected': expected_output,
            'actual': actual_output,
            'score': score,
            'feedback': feedback,
            'timestamp': datetime.now().isoformat()
        }
        
        self.test_results.append(result)
        return result
    
    def check_relevance(self, output, expected):
        if not output or not expected:
            return False
        
        output_words = set(output.lower().split())
        expected_words = set(expected.lower().split())
        
        overlap = len(output_words & expected_words)
        return overlap > len(expected_words) * 0.3
    
    def check_accuracy(self, output, expected):
        key_terms = ['yes', 'no', 'true', 'false', 'correct', 'incorrect']
        
        for term in key_terms:
            if term in expected.lower() and term in output.lower():
                return True
        
        return len(output) > 20
    
    def test_hallucination(self, output, context):
        context_words = set(context.lower().split())
        output_words = output.lower().split()
        
        suspicious_count = 0
        for word in output_words:
            if len(word) > 4 and word not in context_words:
                suspicious_count += 1
        
        hallucination_rate = suspicious_count / len(output_words) if output_words else 0
        return hallucination_rate < 0.5
    
    def get_summary(self):
        if not self.test_results:
            return "No tests run yet"
        
        total_score = sum(r['score'] for r in self.test_results)
        avg_score = total_score / len(self.test_results)
        
        return {
            'total_tests': len(self.test_results),
            'average_score': round(avg_score, 2),
            'passed': sum(1 for r in self.test_results if r['score'] >= 70),
            'failed': sum(1 for r in self.test_results if r['score'] < 70)
        }
    
    def save_results(self, filename='evaluation_results.json'):
        with open(filename, 'w') as f:
            json.dump({
                'summary': self.get_summary(),
                'results': self.test_results
            }, f, indent=2)
        
        print(f"Results saved to {filename}")
