"""
Python Productivity Automation Toolkit
Simple automation tool for everyday tasks
"""

import os
import shutil
import json
from pathlib import Path
from datetime import datetime
import hashlib


class FileAutomator:
    """Handles file organization and duplicate detection"""
    
    def __init__(self, directory):
        self.directory = Path(directory)
    
    def organize_by_extension(self):
        # Map file types to folders - can add more as needed
        extension_map = {
            'Documents': ['.pdf', '.doc', '.docx', '.txt'],
            'Images': ['.jpg', '.jpeg', '.png', '.gif'],
            'Videos': ['.mp4', '.avi', '.mkv', '.mov'],
            'Archives': ['.zip', '.rar', '.tar', '.gz']
        }
        
        # Go through each file and organize
        for file_path in self.directory.iterdir():
            if file_path.is_file():
                ext = file_path.suffix.lower()
                folder = self._find_folder(ext, extension_map)
                self._move_to_folder(file_path, folder)
        
        return "Files organized successfully"
    
    def _find_folder(self, ext, extension_map):
        # Figure out which folder this extension belongs to
        for folder, extensions in extension_map.items():
            if ext in extensions:
                return folder
        return 'Others'  # catch-all for unknown types
    
    def _move_to_folder(self, file_path, folder_name):
        # Create folder if it doesn't exist
        dest_folder = self.directory / folder_name
        dest_folder.mkdir(exist_ok=True)
        
        # Handle files with same name
        dest_path = dest_folder / file_path.name
        if dest_path.exists():
            # Add timestamp to make it unique
            timestamp = datetime.now().strftime('%H%M%S')
            dest_path = dest_folder / f"{file_path.stem}_{timestamp}{file_path.suffix}"
        
        shutil.move(str(file_path), str(dest_path))
    
    def find_duplicates(self):
        """Find duplicate files using hash comparison"""
        hash_map = {}
        duplicates = []
        
        # Calculate hash for each file
        for file_path in self.directory.rglob('*'):
            if file_path.is_file():
                file_hash = self._get_file_hash(file_path)
                
                if file_hash in hash_map:
                    # Found a duplicate!
                    duplicates.append((str(file_path), str(hash_map[file_hash])))
                else:
                    hash_map[file_hash] = file_path
        
        return duplicates
    
    def _get_file_hash(self, file_path):
        # MD5 hash to compare file contents
        hash_obj = hashlib.md5()
        with open(file_path, 'rb') as f:
            # Read in chunks for large files
            while chunk := f.read(8192):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()


class TaskAutomator:
    """Manage and execute automation tasks"""
    
    def __init__(self, tasks_file='tasks.json'):
        self.tasks_file = Path(tasks_file)
        self.tasks = self._load_tasks()
    
    def _load_tasks(self):
        if self.tasks_file.exists():
            with open(self.tasks_file, 'r') as f:
                return json.load(f)
        return []
    
    def add_task(self, task_name, task_type, params):
        """Add a new task to the queue"""
        task = {
            'id': len(self.tasks) + 1,
            'name': task_name,
            'type': task_type,
            'params': params,
            'created': datetime.now().isoformat(),
            'status': 'pending'
        }
        self.tasks.append(task)
        self._save_tasks()
        return task['id']
    
    def _save_tasks(self):
        with open(self.tasks_file, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def execute_task(self, task_id):
        """Run a specific task by ID"""
        # Find the task
        task = None
        for t in self.tasks:
            if t['id'] == task_id:
                task = t
                break
        
        if not task:
            return "Task not found"
        
        # Execute based on task type
        if task['type'] == 'organize':
            automator = FileAutomator(task['params']['directory'])
            result = automator.organize_by_extension()
        elif task['type'] == 'backup':
            result = self._create_backup(task['params']['source'], task['params']['dest'])
        else:
            result = "Unknown task type"
        
        # Mark as completed
        task['status'] = 'completed'
        task['completed'] = datetime.now().isoformat()
        self._save_tasks()
        
        return result
    
    def _create_backup(self, source, dest):
        # Create timestamped backup
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"backup_{timestamp}"
        dest_path = Path(dest) / backup_name
        
        shutil.copytree(source, dest_path)
        return f"Backup created at {dest_path}"
    
    def get_pending_tasks(self):
        """Get all tasks that haven't been completed yet"""
        pending = []
        for task in self.tasks:
            if task['status'] == 'pending':
                pending.append(task)
        return pending


class DataProcessor:
    """Process and transform text data"""
    
    @staticmethod
    def clean_text_file(input_file, output_file):
        """Clean up text files - remove extra whitespace etc"""
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove extra whitespace
        cleaned = content.strip()
        cleaned = ' '.join(cleaned.split())
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(cleaned)
        
        return f"Processed {input_file} -> {output_file}"
    
    @staticmethod
    def merge_text_files(input_files, output_file, separator='\n\n'):
        """Combine multiple text files"""
        merged_content = []
        
        for file_path in input_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                merged_content.append(f.read())
        
        # Join all content
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(separator.join(merged_content))
        
        return f"Merged {len(input_files)} files into {output_file}"
    
    @staticmethod
    def generate_report(data, output_file):
        """Create a simple text report"""
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=" * 50 + "\n")
            f.write("AUTOMATION REPORT\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            for key, value in data.items():
                f.write(f"{key}: {value}\n")
        
        return f"Report generated at {output_file}"


# Demo functions to show how it works
def demo_file_organization():
    print("\n=== File Organization Demo ===")
    downloads = Path.home() / "Downloads"
    
    if downloads.exists():
        automator = FileAutomator(str(downloads))
        result = automator.organize_by_extension()
        print(f"Result: {result}")
    else:
        print("Downloads folder not found - demo skipped")


def demo_task_automation():
    print("\n=== Task Automation Demo ===")
    scheduler = TaskAutomator()
    
    # Add a sample task
    task_id = scheduler.add_task(
        "Organize Downloads",
        "organize",
        {"directory": str(Path.home() / "Downloads")}
    )
    print(f"Created task ID: {task_id}")
    
    # Check pending tasks
    pending = scheduler.get_pending_tasks()
    print(f"Pending tasks: {len(pending)}")


def demo_data_processing():
    print("\n=== Data Processing Demo ===")
    
    # Sample data for report
    sample_data = {
        'Files Processed': 42,
        'Tasks Completed': 15,
        'Space Saved': '2.5 GB',
        'Status': 'Success'
    }
    
    output = "automation_report.txt"
    result = DataProcessor.generate_report(sample_data, output)
    print(f"Result: {result}")


def main():
    """Run all demos"""
    print("Python Productivity Automation Toolkit")
    print("=" * 50)
    
    demo_file_organization()
    demo_task_automation()
    demo_data_processing()
    
    print("\n" + "=" * 50)
    print("All demos completed!")


if __name__ == "__main__":
    main()
