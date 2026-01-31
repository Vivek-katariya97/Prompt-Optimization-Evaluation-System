from evaluator import PromptEvaluator
from optimizer import PromptOptimizer


def run_demo():
    print("Prompt Optimization & Evaluation System")
    print("=" * 50)
    
    evaluator = PromptEvaluator()
    optimizer = PromptOptimizer()
    
    optimizer.add_variant(
        'basic',
        'Answer this question: {input}'
    )
    
    optimizer.add_variant(
        'detailed',
        'Please provide a detailed answer to: {input}\nBe specific and accurate.'
    )
    
    optimizer.add_variant(
        'structured',
        'Question: {input}\n\nInstructions:\n1. Read carefully\n2. Provide accurate answer\n3. Be concise'
    )
    
    test_cases = [
        {
            'input': 'What is Python?',
            'expected': 'Python is a programming language',
            'actual': 'Python is a high-level programming language used for various applications'
        },
        {
            'input': 'How does ML work?',
            'expected': 'ML uses data to learn patterns',
            'actual': 'Machine learning algorithms analyze data to identify patterns and make predictions'
        }
    ]
    
    print("\nTesting prompt variants...")
    for variant in ['basic', 'detailed', 'structured']:
        score = optimizer.test_variant(variant, evaluator, test_cases)
        print(f"{variant}: {score:.1f}")
    
    print("\n" + "=" * 50)
    print("Comparison Results:")
    for result in optimizer.compare_variants():
        print(f"{result['variant']}: {result['avg_score']:.1f} ({result['tests_run']} tests)")
    
    best = optimizer.get_best_prompt()
    print(f"\nBest prompt: {best['name']} (score: {best['avg_score']:.1f})")
    
    summary = evaluator.get_summary()
    print(f"\nTotal tests: {summary['total_tests']}")
    print(f"Average score: {summary['average_score']}")
    print(f"Passed: {summary['passed']}, Failed: {summary['failed']}")
    
    evaluator.save_results()


if __name__ == '__main__':
    run_demo()
