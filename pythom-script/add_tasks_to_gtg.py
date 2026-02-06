#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import uuid
import json
import os
import shutil

# Chemins des fichiers
GTG_DATA_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_DATA_FILE + '.backup_' + datetime.now().strftime('%Y%m%d_%H%M%S')

# Lire les tâches depuis notre fichier JSON
with open('todos_final.json', 'r') as f:
    todos = json.load(f)

# Créer une sauvegarde avant de modifier
print("🔄 Création d'une sauvegarde du fichier GTG existant...")
shutil.copy2(GTG_DATA_FILE, BACKUP_FILE)
print(f"✅ Sauvegarde créée: {BACKUP_FILE}")

# Parser le fichier GTG existant
print("📖 Lecture du fichier GTG existant...")
tree = ET.parse(GTG_DATA_FILE)
root = tree.getroot()

# Trouver les éléments existants
taglist = root.find('taglist')
tasklist = root.find('tasklist')

if taglist is None or tasklist is None:
    print("❌ Erreur: Structure du fichier GTG invalide")
    exit(1)

# Ajouter nos tags personnalisés si ils n'existent pas
def add_tag_if_not_exists(tag_name):
    """Ajoute un tag s'il n'existe pas déjà"""
    for tag in taglist.findall('tag'):
        if tag.get('name') == tag_name:
            return tag.get('id')
    
    # Créer un nouvel UUID pour le tag
    tag_id = str(uuid.uuid4())
    new_tag = ET.SubElement(taglist, 'tag', id=tag_id, name=tag_name)
    return tag_id

# Ajouter nos tags
combat_tag_id = add_tag_if_not_exists('Combat')
gameplay_tag_id = add_tag_if_not_exists('Gameplay')
technical_tag_id = add_tag_if_not_exists('Technical')
doc_tag_id = add_tag_if_not_exists('Documentation')
refactor_tag_id = add_tag_if_not_exists('Refactoring')
rpg_tag_id = add_tag_if_not_exists('RPG-IRC-Bot')

print(f"✅ Tags configurés: Combat, Gameplay, Technical, Documentation, Refactoring, RPG-IRC-Bot")

# Fonction pour déterminer les tags d'une tâche
def get_tags_for_task(task_content):
    tags = []
    content_lower = task_content.lower()
    
    if any(word in content_lower for word in ['combat', 'pvp', 'fight', 'battle']):
        tags.append(combat_tag_id)
    if any(word in content_lower for word in ['quest', 'npc', 'interaction']):
        tags.append(gameplay_tag_id)
    if any(word in content_lower for word in ['database', 'web', 'interface', 'api']):
        tags.append(technical_tag_id)
    if any(word in content_lower for word in ['documentation', 'guide', 'reference']):
        tags.append(doc_tag_id)
    if any(word in content_lower for word in ['refactor', 'clean', 'improve', 'optimize']):
        tags.append(refactor_tag_id)
    
    # Toujours ajouter le tag du projet
    tags.append(rpg_tag_id)
    
    return tags

# Ajouter nos tâches
print("🔄 Ajout des tâches au fichier GTG...")
added_count = 0

for i, task in enumerate(todos, 1):
    # Créer un UUID pour la tâche
    task_id = str(uuid.uuid4())
    
    # Créer l'élément tâche
    new_task = ET.SubElement(tasklist, 'task', 
                           id=task_id, 
                           status='Active', 
                           uuid=task_id, 
                           recurring='False')
    
    # Ajouter les tags
    tags_element = ET.SubElement(new_task, 'tags')
    task_tags = get_tags_for_task(task['content'])
    for tag_id in task_tags:
        ET.SubElement(tags_element, 'tag', id=tag_id)
    
    # Ajouter le titre
    title = ET.SubElement(new_task, 'title')
    title.text = task['content']
    
    # Ajouter les dates
    dates = ET.SubElement(new_task, 'dates')
    added = ET.SubElement(dates, 'added')
    added.text = datetime.now().strftime('%Y-%m-%d')
    modified = ET.SubElement(dates, 'modified')
    modified.text = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')
    
    # Ajouter la partie recurring
    recurring = ET.SubElement(new_task, 'recurring', enabled='false')
    ET.SubElement(recurring, 'term').text = 'None'
    ET.SubElement(recurring, 'updated_date').text = '9999-12-30'
    
    # Ajouter les sous-tâches (vide pour nos tâches)
    ET.SubElement(new_task, 'subtasks')
    
    # Ajouter le contenu avec CDATA
    content = ET.SubElement(new_task, 'content')
    content.text = f"Task from RPG IRC Bot TODO.md\n\nPriority: {task['priority']}"
    
    added_count += 1
    
    if i % 10 == 0:
        print(f"   Ajoutées: {i}/{len(todos)} tâches...")

print(f"✅ Toutes les tâches ajoutées: {added_count}/{len(todos)}")

# Formater le XML pour qu'il soit lisible
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

# Écrire le fichier mis à jour
print("💾 Sauvegarde du fichier GTG mis à jour...")
with open(GTG_DATA_FILE, 'wb') as f:
    f.write(pretty_xml)

print("✅ Export GTG terminé avec succès !")
print()
print("📊 Résumé:")
print(f"- Tâches ajoutées: {added_count}")
print(f"- Tags créés: 6 (Combat, Gameplay, Technical, Documentation, Refactoring, RPG-IRC-Bot)")
print(f"- Sauvegarde créée: {BACKUP_FILE}")
print(f"- Fichier mis à jour: {GTG_DATA_FILE}")
print()
print("🎯 Prochaines étapes:")
print("1. Redémarrez GTG pour voir les nouvelles tâches")
print("2. Filtrez par le tag 'RPG-IRC-Bot' pour voir toutes les tâches du projet")
print("3. Utilisez les autres tags pour organiser votre travail")
print()
print("⚠️  Si vous rencontrez des problèmes, vous pouvez restaurer la sauvegarde avec:")
print(f"   cp {BACKUP_FILE} {GTG_DATA_FILE}")