from evaluator import PromptEvaluator
from optimizer import PromptOptimizer


def test_qa_prompts():
    evaluator = PromptEvaluator()
    
    qa_tests = [
        {
            'prompt': 'What is the capital of France?',
            'input': 'France capital',
            'expected': 'Paris',
            'actual': 'The capital of France is Paris'
        },
        {
            'prompt': 'Explain photosynthesis',
            'input': 'photosynthesis process',
            'expected': 'plants convert light to energy',
            'actual': 'Photosynthesis is the process where plants use sunlight to create energy'
        },
        {
            'prompt': 'What is 2+2?',
            'input': '2+2',
            'expected': '4',
            'actual': 'The answer is 4'
        }
    ]
    
    print("Testing QA Prompts...")
    for test in qa_tests:
        result = evaluator.evaluate_prompt(
            test['prompt'],
            test['input'],
            test['expected'],
            test['actual']
        )
        print(f"Score: {result['score']}/100 - {test['prompt'][:40]}")
    
    return evaluator


def test_summarization_prompts():
    evaluator = PromptEvaluator()
    
    summary_tests = [
        {
            'prompt': 'Summarize this text',
            'input': 'Long article about climate change and its effects',
            'expected': 'climate change effects on environment',
            'actual': 'Climate change is causing significant environmental impacts globally'
        },
        {
            'prompt': 'Give me key points',
            'input': 'Research paper on AI ethics',
            'expected': 'AI ethics concerns and guidelines',
            'actual': 'The paper discusses ethical considerations in AI development'
        }
    ]
    
    print("\nTesting Summarization Prompts...")
    for test in summary_tests:
        result = evaluator.evaluate_prompt(
            test['prompt'],
            test['input'],
            test['expected'],
            test['actual']
        )
        print(f"Score: {result['score']}/100 - {test['prompt'][:40]}")
    
    return evaluator


def test_hallucination_detection():
    evaluator = PromptEvaluator()
    
    context = "Python is a programming language created by Guido van Rossum"
    
    good_output = "Python was created by Guido van Rossum and is widely used"
    bad_output = "Python was invented by John Smith in 1985 at MIT university"
    
    good_result = evaluator.test_hallucination(good_output, context)
    bad_result = evaluator.test_hallucination(bad_output, context)
    
    print("\nHallucination Detection Test:")
    print(f"Good output (should pass): {'PASS' if good_result else 'FAIL'}")
    print(f"Bad output (should fail): {'PASS' if not bad_result else 'FAIL'}")


def optimize_instruction_clarity():
    optimizer = PromptOptimizer()
    evaluator = PromptEvaluator()
    
    optimizer.add_variant('vague', 'Tell me about {topic}')
    optimizer.add_variant('clear', 'Provide a brief explanation of {topic} in 2-3 sentences')
    optimizer.add_variant('specific', 'Explain {topic}:\n- Definition\n- Key points\n- Examples')
    
    test_data = [
        {
            'topic': 'machine learning',
            'input': 'ML',
            'expected': 'ML is AI technique for pattern recognition',
            'actual': 'Machine learning uses algorithms to learn from data'
        }
    ]
    
    print("\nOptimizing Instruction Clarity...")
    for variant in ['vague', 'clear', 'specific']:
        score = optimizer.test_variant(variant, evaluator, test_data)
        print(f"{variant.capitalize()}: {score:.1f}/100")
    
    best = optimizer.get_best_prompt()
    print(f"\nMost effective: {best['name']}")


def run_all_tests():
    print("=" * 60)
    print("Prompt Evaluation Test Suite")
    print("=" * 60)
    
    qa_eval = test_qa_prompts()
    sum_eval = test_summarization_prompts()
    test_hallucination_detection()
    optimize_instruction_clarity()
    
    print("\n" + "=" * 60)
    print("QA Summary:", qa_eval.get_summary())
    print("Summarization Summary:", sum_eval.get_summary())
    print("=" * 60)


if __name__ == '__main__':
    run_all_tests()
