#!/usr/bin/env python3

"""
GTG Import Tool for RPG IRC Bot
===============================

This tool provides import functionality for Getting Things GNOME (GTG).
It can import XML files in GTG format and merge them with existing GTG data.

Usage:
    gtg_import_tool.py <input_file.xml> [options]
    
Options:
    --output FILE    Specify output GTG data file (default: ~/.local/share/gtg/gtg_data.xml)
    --backup         Create backup before importing (default: True)
    --dry-run        Show what would be imported without making changes
    --help           Show this help message

Examples:
    gtg_import_tool.py todo_export_gtg.xml
    gtg_import_tool.py tasks.xml --output custom_gtg_data.xml
    gtg_import_tool.py import.xml --dry-run
"""

import sys
import os
import shutil
import xml.etree.ElementTree as ET
from datetime import datetime
import argparse

class GTGImportTool:
    def __init__(self):
        self.default_gtg_file = os.path.expanduser("~/.local/share/gtg/gtg_data.xml")
        self.backup_dir = os.path.expanduser("~/.local/share/gtg/backups")
        
    def parse_arguments(self):
        """Parse command line arguments"""
        parser = argparse.ArgumentParser(
            description="GTG Import Tool - Import tasks into Getting Things GNOME",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog=self.__doc__
        )
        
        parser.add_argument("input_file", help="XML file to import")
        parser.add_argument("--output", help="Output GTG data file")
        parser.add_argument("--no-backup", action="store_true", help="Disable backup creation")
        parser.add_argument("--dry-run", action="store_true", help="Dry run - show changes without importing")
        parser.add_argument("--verbose", action="store_true", help="Verbose output")
        
        return parser.parse_args()
    
    def log(self, message, verbose_only=False):
        """Log messages with optional verbosity"""
        if not verbose_only or (verbose_only and getattr(self.args, 'verbose', False)):
            print(message)
    
    def read_xml_file(self, file_path):
        """Read and parse XML file"""
        try:
            tree = ET.parse(file_path)
            return tree.getroot()
        except ET.ParseError as e:
            print(f"❌ Error parsing XML file {file_path}: {e}")
            return None
        except FileNotFoundError:
            print(f"❌ Error: File not found: {file_path}")
            return None
        except Exception as e:
            print(f"❌ Error reading file {file_path}: {e}")
            return None
    
    def write_xml_file(self, file_path, root):
        """Write XML file"""
        try:
            # Create directories if they don't exist
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Write with proper XML declaration and formatting
            tree = ET.ElementTree(root)
            tree.write(file_path, encoding="UTF-8", xml_declaration=True)
            
            # Pretty print the XML
            self.pretty_print_xml(file_path)
            
            return True
        except Exception as e:
            print(f"❌ Error writing file {file_path}: {e}")
            return False
    
    def pretty_print_xml(self, file_path):
        """Pretty print XML file"""
        try:
            # Read the file
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Simple pretty printing (this could be enhanced)
            pretty_content = content.replace('><', '>\n<')
            
            # Write back
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(pretty_content)
                
        except Exception as e:
            print(f"⚠️  Could not pretty print XML: {e}")
    
    def create_backup(self, original_file):
        """Create backup of original GTG data file"""
        try:
            # Ensure backup directory exists
            os.makedirs(self.backup_dir, exist_ok=True)
            
            # Create backup filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = os.path.join(self.backup_dir, f"gtg_data_backup_{timestamp}.xml")
            
            # Copy file
            shutil.copy2(original_file, backup_file)
            
            self.log(f"✅ Backup created: {backup_file}")
            return backup_file
            
        except Exception as e:
            print(f"❌ Error creating backup: {e}")
            return None
    
    def extract_tasks_from_xml(self, xml_root):
        """Extract tasks from GTG XML format"""
        tasks = []
        
        # Find all task elements
        for task_elem in xml_root.findall('.//task'):
            task = {
                'id': task_elem.get('id', f'task_{len(tasks)+1}'),
                'title': task_elem.findtext('title', 'Untitled Task'),
                'description': task_elem.findtext('description', ''),
                'status': task_elem.findtext('status', 'backlog'),
                'priority': task_elem.findtext('priority', 'medium'),
                'context': task_elem.findtext('context', 'development'),
                'created': task_elem.findtext('created', datetime.now().strftime("%Y-%m-%d")),
                'due': task_elem.findtext('due', ''),
                'completed': task_elem.findtext('completed', ''),
                'tags': []
            }
            
            # Extract tags
            tags_elem = task_elem.find('tags')
            if tags_elem is not None:
                for tag_elem in tags_elem.findall('tag'):
                    task['tags'].append(tag_elem.text)
            
            tasks.append(task)
        
        return tasks
    
    def find_highest_task_id(self, xml_root):
        """Find the highest task ID in existing GTG data"""
        highest_id = 0
        
        for task_elem in xml_root.findall('.//task'):
            task_id = task_elem.get('id', '')
            if task_id.startswith('task_'):
                try:
                    num = int(task_id[5:])
                    if num > highest_id:
                        highest_id = num
                except ValueError:
                    continue
        
        return highest_id
    
    def merge_tasks(self, existing_root, new_tasks):
        """Merge new tasks into existing GTG data"""
        # Find tasks element
        tasks_elem = existing_root.find('tasks')
        if tasks_elem is None:
            print("❌ Error: Could not find tasks element in GTG data")
            return False
        
        # Find highest existing task ID
        highest_id = self.find_highest_task_id(existing_root)
        
        # Add new tasks
        for task in new_tasks:
            highest_id += 1
            task_id = f'task_{highest_id}'
            
            # Create task element
            new_task_elem = ET.SubElement(tasks_elem, 'task', {'id': task_id})
            
            # Add task elements
            ET.SubElement(new_task_elem, 'title').text = task['title']
            ET.SubElement(new_task_elem, 'description').text = task['description']
            ET.SubElement(new_task_elem, 'status').text = task['status']
            ET.SubElement(new_task_elem, 'priority').text = task['priority']
            
            # Add tags
            tags_elem = ET.SubElement(new_task_elem, 'tags')
            for tag in task['tags']:
                ET.SubElement(tags_elem, 'tag').text = tag
            
            # Add context and dates
            ET.SubElement(new_task_elem, 'context').text = task['context']
            ET.SubElement(new_task_elem, 'created').text = task['created']
            ET.SubElement(new_task_elem, 'due').text = task['due']
            ET.SubElement(new_task_elem, 'completed').text = task['completed']
        
        # Update statistics
        self.update_statistics(existing_root, len(new_tasks))
        
        return True
    
    def update_statistics(self, xml_root, new_task_count):
        """Update statistics in GTG metadata"""
        metadata_elem = xml_root.find('metadata')
        if metadata_elem is None:
            return
        
        # Get current statistics
        total_tasks_elem = metadata_elem.find('total_tasks')
        completed_tasks_elem = metadata_elem.find('completed_tasks')
        
        if total_tasks_elem is not None:
            current_total = int(total_tasks_elem.text)
            total_tasks_elem.text = str(current_total + new_task_count)
        
        # Count completed tasks in new import
        completed_count = sum(1 for task in self.new_tasks if task['status'] == 'completed')
        
        if completed_tasks_elem is not None:
            current_completed = int(completed_tasks_elem.text)
            completed_tasks_elem.text = str(current_completed + completed_count)
    
    def validate_gtg_xml(self, xml_root):
        """Validate GTG XML structure"""
        required_elements = ['metadata', 'tags', 'contexts', 'tasks']
        
        for elem_name in required_elements:
            if xml_root.find(elem_name) is None:
                print(f"❌ Error: Missing required element: {elem_name}")
                return False
        
        return True
    
    def run_import(self):
        """Main import process"""
        # Parse arguments
        self.args = self.parse_arguments()
        
        if not os.path.exists(self.args.input_file):
            print(f"❌ Error: Input file not found: {self.args.input_file}")
            return False
        
        # Set output file
        output_file = self.args.output if self.args.output else self.default_gtg_file
        
        self.log(f"🚀 Starting GTG Import Process")
        self.log(f"📦 Input file: {self.args.input_file}")
        self.log(f"💾 Output file: {output_file}")
        
        # Read input file
        self.log("📖 Reading input file...")
        input_root = self.read_xml_file(self.args.input_file)
        if input_root is None:
            return False
        
        # Extract tasks from input
        self.new_tasks = self.extract_tasks_from_xml(input_root)
        self.log(f"✅ Found {len(self.new_tasks)} tasks to import")
        
        # Dry run mode
        if self.args.dry_run:
            self.log("🔍 Dry run - showing what would be imported:")
            for i, task in enumerate(self.new_tasks[:5], 1):  # Show first 5 tasks
                self.log(f"  {i}. {task['title']} ({task['status']}, {task['priority']})")
            if len(self.new_tasks) > 5:
                self.log(f"  ... and {len(self.new_tasks) - 5} more tasks")
            self.log("💡 Use --no-dry-run to actually import")
            return True
        
        # Read existing GTG data
        if os.path.exists(output_file):
            self.log("📖 Reading existing GTG data...")
            existing_root = self.read_xml_file(output_file)
            if existing_root is None:
                return False
            
            # Validate existing GTG data
            if not self.validate_gtg_xml(existing_root):
                return False
        else:
            print(f"⚠️  Warning: GTG data file not found, creating new one: {output_file}")
            # Create basic GTG structure
            existing_root = ET.Element("gtg_data")
            metadata = ET.SubElement(existing_root, "metadata")
            ET.SubElement(metadata, "title").text = "GTG Data"
            ET.SubElement(metadata, "version").text = "1.0"
            ET.SubElement(metadata, "total_tasks").text = "0"
            ET.SubElement(metadata, "completed_tasks").text = "0"
            ET.SubElement(existing_root, "tags")
            ET.SubElement(existing_root, "contexts")
            ET.SubElement(existing_root, "tasks")
        
        # Create backup if requested
        if not self.args.no_backup and os.path.exists(output_file):
            self.create_backup(output_file)
        
        # Merge tasks
        self.log("🔗 Merging tasks...")
        if not self.merge_tasks(existing_root, self.new_tasks):
            return False
        
        # Write updated GTG data
        self.log("💾 Writing updated GTG data...")
        if self.write_xml_file(output_file, existing_root):
            self.log(f"🎉 Successfully imported {len(self.new_tasks)} tasks into GTG!")
            self.log("💡 You can now open GTG to see the imported tasks")
            return True
        else:
            return False

# Main execution
if __name__ == "__main__":
    import_tool = GTGImportTool()
    
    try:
        success = import_tool.run_import()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n🛑 Import cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)