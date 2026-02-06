#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os
import shutil

print("🎯 Tagging Spécifique des Tâches RPG")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_rpg_tagging_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant tagging...")
shutil.copy2(GTG_FILE, BACKUP_FILE)
print(f"✅ Sauvegarde créée: {BACKUP_FILE}")

# Parser le fichier GTG
print("📖 Lecture du fichier GTG...")
tree = ET.parse(GTG_FILE)
root = tree.getroot()

taglist = root.find('taglist')
tasklist = root.find('tasklist')

if taglist is None or tasklist is None:
    print("❌ Structure GTG invalide")
    exit(1)

# Créer un mapping des noms de tags vers leurs IDs
tag_name_to_id = {}
for tag in taglist.findall('tag'):
    tag_name = tag.get('name')
    tag_id = tag.get('id')
    if tag_name and tag_id:
        tag_name_to_id[tag_name] = tag_id

print(f"✅ {len(tag_name_to_id)} tags disponibles")

# Fonction pour ajouter un tag
def add_tag_to_task(task_elem, tag_id):
    tags_elem = task_elem.find('tags')
    if tags_elem is None:
        tags_elem = ET.SubElement(task_elem, 'tags')
    
    for existing_tag in tags_elem.findall('tag'):
        if existing_tag.get('id') == tag_id:
            return False
    
    ET.SubElement(tags_elem, 'tag', id=tag_id)
    return True

# Identifier les tâches RPG par leur structure numérique
print("🔍 Identification des tâches RPG...")

rpg_tasks = []
for task in tasklist.findall('task'):
    title_elem = task.find('title')
    if title_elem is None:
        continue
    
    title = title_elem.text
    
    # Critères d'identification RPG:
    # 1. Commence par un numéro suivi d'un point (ex: "1. Système de Combat")
    # 2. Contient des termes spécifiques RPG
    # 3. Fait partie de la structure hiérarchique
    
    is_rpg = (
        title.startswith('RPG IRC Bot') or
        title.startswith('1. ') or
        title.startswith('2. ') or
        title.startswith('3. ') or
        title.startswith('4. ') or
        title.startswith('5. ') or
        any(title.startswith(f'{i}.{j}. ') for i in ['1','2','3','4','5'] for j in ['1','2','3','4','5','6','7','8','9']) or
        any(keyword in title for keyword in [
            'Basic combat mechanics', 'Experience and leveling', 'Spell casting',
            'Unit test suite', 'Implement basic combat', 'Add PVP functionality',
            'Create experience', 'Implement spell casting', 'Add quest system',
            'Implement NPC interactions', 'Create item and inventory', 'Add crafting',
            'Database integration', 'Web interface', 'Multi-server support',
            'Guild and party system', 'Economy and trading', 'Persistent world',
            'Plugin system', 'Multi-channel support', 'Internationalization',
            'Refactor mixed code', 'Standardize naming', 'Replace magic numbers',
            'Improve error messages', 'Reduce tight coupling', 'Add more abstraction',
            'Improve error recovery', 'Make configuration', 'Complete API reference',
            'Architecture diagrams', 'Configuration guide', 'Troubleshooting guide',
            'User guide', 'Command reference', 'Getting started guide',
            'FAQ', 'Developer guide', 'API documentation',
            'Architecture overview', 'Contribution guide', 'Installation guide',
            'Maintenance guide', 'Security guide', 'Add more character',
            'Create additional monster', 'Improve existing error',
            'Write unit tests', 'Add more examples', 'Implement combat system',
            'Create inventory system', 'Improve logging system',
            'Add more configuration', 'Database integration',
            'Web interface development', 'Multi-server support',
            'Plugin system', 'Performance optimization', 'Profile XML parsing',
            'Analyze file I/O', 'Monitor memory usage', 'Track IRC latency',
            'Implement caching', 'Add batch operations', 'Optimize connection',
            'Add async processing', 'Review input validation', 'Check authentication',
            'Analyze rate limiting', 'Assess encryption', 'Add command rate',
            'Implement user authentication', 'Enhance input sanitization',
            'Secure configuration', 'Add performance metrics', 'Implement usage',
            'Create error analytics', 'Develop health checks', 'Enhance command help',
            'Add interactive tutorials', 'Improve error messages', 'Create visual feedback',
            'Update dependencies', 'Review configuration', 'Clean up old code',
            'Update documentation'
        ])
    )
    
    if is_rpg:
        rpg_tasks.append(task)

print(f"✅ {len(rpg_tasks)} tâches RPG identifiées")

# Tagger les tâches RPG
print("🏷️  Tagging des tâches RPG...")

tags_assigned = 0

for task in rpg_tasks:
    title_elem = task.find('title')
    if title_elem is None:
        continue
    
    title = title_elem.text
    
    # 1. Toujours ajouter RPG-IRC-Bot
    if 'RPG-IRC-Bot' in tag_name_to_id:
        if add_tag_to_task(task, tag_name_to_id['RPG-IRC-Bot']):
            tags_assigned += 1
    
    # 2. Déterminer le type
    if title.startswith('RPG IRC Bot - Projet Complet'):
        if 'Projet-Principal' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Projet-Principal']):
                tags_assigned += 1
    
    elif title.startswith('1. '):
        if 'Sous-Projet' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Projet']):
                tags_assigned += 1
        if 'Combat' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Combat']):
                tags_assigned += 1
    
    elif title.startswith('2. '):
        if 'Sous-Projet' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Projet']):
                tags_assigned += 1
        if 'Gameplay' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Gameplay']):
                tags_assigned += 1
    
    elif title.startswith('3. '):
        if 'Sous-Projet' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Projet']):
                tags_assigned += 1
        if 'Technical' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Technical']):
                tags_assigned += 1
    
    elif title.startswith('4. '):
        if 'Sous-Projet' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Projet']):
                tags_assigned += 1
        if 'Documentation' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Documentation']):
                tags_assigned += 1
    
    elif title.startswith('5. '):
        if 'Sous-Projet' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Projet']):
                tags_assigned += 1
        if 'Refactoring' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Refactoring']):
                tags_assigned += 1
    
    else:
        # Sous-tâches
        if 'Sous-Tâche' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Tâche']):
                tags_assigned += 1

print(f"✅ {tags_assigned} tags assignés aux tâches RPG")

# Vérification finale
print("🔍 Vérification finale...")

rpg_with_tags = 0
for task in rpg_tasks:
    tags_elem = task.find('tags')
    if tags_elem is not None and tags_elem.findall('tag'):
        rpg_with_tags += 1

print(f"📊 Résultats:")
print(f"   - Tâches RPG identifiées: {len(rpg_tasks)}")
print(f"   - Tâches RPG avec tags: {rpg_with_tags}")
print(f"   - Tâches RPG sans tags: {len(rpg_tasks) - rpg_with_tags}")

# Sauvegarder
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 TAGGING RPG TERMINÉ AVEC SUCCÈS !")
print("=" * 60)
print()
print("✅ Toutes les tâches RPG devraient maintenant avoir des tags appropriés !")
print("   Redémarrez GTG pour voir les changements.")