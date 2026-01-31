<<<<<<< HEAD
# Prompt Optimization & Evaluation System

A Python-based system for testing and optimizing prompts for QA and summarization tasks.

## Features

- **Prompt Testing**: Test multiple prompt variants and compare performance
- **Evaluation Metrics**: Measure relevance, accuracy, and consistency
- **Hallucination Detection**: Identify potential factual errors
- **Optimization**: Find best performing prompts through iteration

## Files

- `prompt_evaluator.py` - Core evaluation and optimization classes
- `test_prompts.py` - Test suite for QA and summarization prompts
- `evaluation_results.json` - Saved test results

## Usage

Run the demo:
```bash
python prompt_evaluator.py
```

Run full test suite:
```bash
python test_prompts.py
```

## Example

```python
from prompt_evaluator import PromptEvaluator, PromptOptimizer

evaluator = PromptEvaluator()
optimizer = PromptOptimizer()

# Add prompt variants
optimizer.add_variant('basic', 'Answer: {input}')
optimizer.add_variant('detailed', 'Provide detailed answer: {input}')

# Test variants
test_cases = [...]
optimizer.test_variant('basic', evaluator, test_cases)

# Get best prompt
best = optimizer.get_best_prompt()
```

## Evaluation Criteria

- **Relevance**: Keyword overlap with expected output (30% threshold)
- **Accuracy**: Presence of key terms and response length
- **Consistency**: Minimum response length requirements
- **Hallucination**: Detection of unsupported claims

## Author

Built to demonstrate prompt engineering and evaluation techniques for AI systems.
=======
# Python Productivity Automation Toolkit

A Python-based automation toolkit designed to streamline routine productivity tasks using modular scripts and reusable utility functions.

## Features

- **File Organization**: Automatically organize files by type/extension
- **Duplicate Detection**: Find duplicate files using content hashing
- **Task Automation**: Schedule and execute automation tasks
- **Data Processing**: Clean and merge text files, generate reports
- **Utility Functions**: Reusable helper functions for common tasks

## Project Structure

```
Python Productivity Automation Toolkit/
├── app.py           # Main application with automation classes
├── utils.py         # Reusable utility functions
├── tasks.json       # Task configuration storage
└── README.md        # Documentation
```

## Core Components

### FileAutomator
Handles file management and organization tasks:
- `organize_by_extension()` - Organize files into folders by type
- `find_duplicates()` - Detect duplicate files using MD5 hashing

### TaskAutomator
Manages automated task scheduling:
- `add_task()` - Add new automation tasks
- `execute_task()` - Execute tasks by ID
- `get_pending_tasks()` - View pending tasks

### DataProcessor
Processes and transforms data:
- `clean_text_file()` - Clean and format text files
- `merge_text_files()` - Combine multiple files
- `generate_report()` - Create automated reports

### Utility Functions
Reusable helper functions in `utils.py`:
- File size formatting
- Timestamp generation
- Directory size calculation
- Safe filename creation
- Activity logging

## Usage

Run the demo:
```bash
python app.py
```

Use individual modules:
```python
from app import FileAutomator, TaskAutomator, DataProcessor

# Organize files
automator = FileAutomator("C:/Users/YourName/Downloads")
automator.organize_by_extension()

# Schedule tasks
scheduler = TaskAutomator()
scheduler.add_task("Daily Backup", "backup", {
    "source": "C:/Documents",
    "dest": "D:/Backups"
})

# Process data
DataProcessor.clean_text_file("input.txt", "output.txt")
```

## Technical Implementation

- **Language**: Python 3.x
- **Libraries**: Standard library only (os, shutil, pathlib, json, hashlib, datetime)
- **Design**: Modular class-based architecture
- **File Handling**: Safe file operations with error handling
- **Data Storage**: JSON-based task persistence
- **Extensibility**: Clean code structure for easy feature additions

## Key Highlights

✓ Modular, object-oriented design  
✓ Reusable utility functions  
✓ Well-documented code  
✓ Real-world automation use cases  
✓ No external dependencies  
✓ Production-ready error handling  

## Author

Built as a demonstration of Python automation capabilities and software engineering best practices.
>>>>>>> 685ab449ec0d160f9274ca0033dd78299a6d964a
