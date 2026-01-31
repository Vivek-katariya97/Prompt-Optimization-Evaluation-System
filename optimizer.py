class PromptOptimizer:
    
    def __init__(self):
        self.prompt_variants = {}
        self.best_prompt = None
    
    def add_variant(self, name, prompt_template):
        self.prompt_variants[name] = {
            'template': prompt_template,
            'scores': [],
            'avg_score': 0
        }
    
    def test_variant(self, variant_name, evaluator, test_cases):
        if variant_name not in self.prompt_variants:
            print(f"Variant {variant_name} not found")
            return
        
        variant = self.prompt_variants[variant_name]
        scores = []
        
        for test_case in test_cases:
            prompt = variant['template'].format(**test_case)
            result = evaluator.evaluate_prompt(
                prompt,
                test_case['input'],
                test_case['expected'],
                test_case['actual']
            )
            scores.append(result['score'])
        
        variant['scores'] = scores
        variant['avg_score'] = sum(scores) / len(scores) if scores else 0
        
        if not self.best_prompt or variant['avg_score'] > self.prompt_variants[self.best_prompt]['avg_score']:
            self.best_prompt = variant_name
        
        return variant['avg_score']
    
    def get_best_prompt(self):
        if not self.best_prompt:
            return None
        
        return {
            'name': self.best_prompt,
            'template': self.prompt_variants[self.best_prompt]['template'],
            'avg_score': self.prompt_variants[self.best_prompt]['avg_score']
        }
    
    def compare_variants(self):
        comparison = []
        
        for name, data in self.prompt_variants.items():
            comparison.append({
                'variant': name,
                'avg_score': data['avg_score'],
                'tests_run': len(data['scores'])
            })
        
        return sorted(comparison, key=lambda x: x['avg_score'], reverse=True)
