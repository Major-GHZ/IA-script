#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os

# Lire les tâches depuis le fichier JSON
import json
with open('todos_final.json', 'r') as f:
    todos = json.load(f)

# Créer la structure XML pour GTG
def create_gtg_xml(tasks, output_file):
    # Créer l'élément racine
    root = ET.Element('tasks')
    root.set('version', '0.1')
    
    # Ajouter chaque tâche
    for i, task in enumerate(tasks, 1):
        task_element = ET.SubElement(root, 'task')
        task_element.set('id', str(i))
        
        # Titre de la tâche
        title = ET.SubElement(task_element, 'title')
        title.text = task['content']
        
        # Statut - toutes les tâches sont actives par défaut
        status = ET.SubElement(task_element, 'status')
        status.text = 'Active'
        
        # Date de création
        created = ET.SubElement(task_element, 'created')
        created.text = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Date de modification
        modified = ET.SubElement(task_element, 'modified')
        modified.text = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Priorité (convertir de notre système vers GTG)
        priority_map = {'high': 'High', 'medium': 'Normal', 'low': 'Low'}
        priority = ET.SubElement(task_element, 'priority')
        priority.text = priority_map.get(task['priority'], 'Normal')
        
        # Tags basés sur le contenu
        tags = ET.SubElement(task_element, 'tags')
        
        # Ajouter des tags en fonction du contenu
        content_lower = task['content'].lower()
        if any(word in content_lower for word in ['combat', 'pvp', 'fight', 'battle']):
            tag = ET.SubElement(tags, 'tag')
            tag.text = 'Combat'
        if any(word in content_lower for word in ['quest', 'npc', 'interaction']):
            tag = ET.SubElement(tags, 'tag')
            tag.text = 'Gameplay'
        if any(word in content_lower for word in ['database', 'web', 'interface', 'api']):
            tag = ET.SubElement(tags, 'tag')
            tag.text = 'Technical'
        if any(word in content_lower for word in ['documentation', 'guide', 'reference']):
            tag = ET.SubElement(tags, 'tag')
            tag.text = 'Documentation'
        if any(word in content_lower for word in ['refactor', 'clean', 'improve', 'optimize']):
            tag = ET.SubElement(tags, 'tag')
            tag.text = 'Refactoring'
        
        # Description
        description = ET.SubElement(task_element, 'description')
        description.text = f"Task from RPG IRC Bot TODO.md\nPriority: {task['priority']}"
    
    # Créer l'arbre XML
    tree = ET.ElementTree(root)
    
    # Formater le XML pour qu'il soit lisible
    xml_str = ET.tostring(root, encoding='utf-8')
    dom = xml.dom.minidom.parseString(xml_str)
    pretty_xml = dom.toprettyxml(indent="  ")
    
    # Écrire dans le fichier
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(pretty_xml)
    
    return len(tasks)

# Créer le fichier XML
output_file = 'rpg_irc_bot_tasks.xml'
task_count = create_gtg_xml(todos, output_file)

print(f"✅ Export GTG terminé !")
print(f"- {task_count} tâches exportées vers {output_file}")
print(f"- Format : XML compatible avec Getting Things Gnome")
print()
print("📋 Instructions pour importer dans GTG :")
print("1. Ouvrez Getting Things Gnome")
print("2. Allez dans Fichier > Importer")
print("3. Sélectionnez le fichier rpg_irc_bot_tasks.xml")
print("4. Les tâches seront importées avec leurs priorités et tags")
print()
print("🎯 Catégories de tags utilisées :")
print("- Combat: Tâches liées au système de combat")
print("- Gameplay: Tâches liées au gameplay et interactions")
print("- Technical: Tâches techniques et d'intégration")
print("- Documentation: Tâches de documentation")
print("- Refactoring: Tâches d'amélioration de code")
print()
print("⚠️  Note: GTG doit être installé pour utiliser ce fichier")
print("   Installation: sudo apt-get install getting-things-gnome")