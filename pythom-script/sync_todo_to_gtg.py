#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import uuid
import json
import os
import shutil
import hashlib
import sys

# Chemins des fichiers
GTG_DATA_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
TODO_FILE = 'TODO.md'
TODOS_JSON_FILE = 'todos_final.json'
LAST_SYNC_FILE = 'last_sync_hash.txt'

print("🔄 Script de Synchronisation GTG - RPG IRC Bot")
print("=" * 50)

# Fonction pour calculer le hash d'un fichier
def file_hash(filepath):
    """Calcule le hash MD5 d'un fichier"""
    hash_md5 = hashlib.md5()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()

# Vérifier si le TODO.md a changé
def check_todo_changed():
    """Vérifie si le TODO.md a été modifié depuis la dernière synchronisation"""
    current_hash = file_hash(TODO_FILE)
    
    if os.path.exists(LAST_SYNC_FILE):
        with open(LAST_SYNC_FILE, 'r') as f:
            last_hash = f.read().strip()
        return current_hash != last_hash
    else:
        return True  # Premier lancement

# Vérifier si le TODO.md a changé
if not check_todo_changed():
    print("⏳ Aucune modification détectée dans TODO.md depuis la dernière synchronisation")
    print("   Pour forcer la synchronisation, utilisez: --force")
    sys.exit(0)

print("📋 Modifications détectées dans TODO.md - Synchronisation en cours...")

# Créer une sauvegarde avant de modifier
print("🔄 Création d'une sauvegarde du fichier GTG existant...")
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
BACKUP_FILE = GTG_DATA_FILE + '.backup_' + timestamp
shutil.copy2(GTG_DATA_FILE, BACKUP_FILE)
print(f"✅ Sauvegarde créée: {BACKUP_FILE}")

# Extraire les tâches du TODO.md
print("📖 Extraction des tâches du TODO.md...")

# Lire et parser le TODO.md pour extraire les tâches
def extract_tasks_from_todo():
    """Extrait les tâches incomplètes du TODO.md"""
    tasks = []
    with open(TODO_FILE, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('- [ ]'):
                task_content = line[6:].strip()  # Enlever "- [ ] "
                if task_content:  # Ignorer les tâches vides
                    tasks.append({
                        'content': task_content,
                        'priority': 'medium',
                        'status': 'pending'
                    })
    return tasks

todos = extract_tasks_from_todo()
print(f"✅ {len(todos)} tâches extraites du TODO.md")

# Sauvegarder dans le fichier JSON pour référence
with open(TODOS_JSON_FILE, 'w') as f:
    json.dump(todos, f, indent=2)

# Parser le fichier GTG existant
print("📖 Lecture du fichier GTG existant...")
tree = ET.parse(GTG_DATA_FILE)
root = tree.getroot()

# Trouver les éléments existants
taglist = root.find('taglist')
tasklist = root.find('tasklist')

if taglist is None or tasklist is None:
    print("❌ Erreur: Structure du fichier GTG invalide")
    sys.exit(1)

# Créer un mapping des tâches existantes pour éviter les doublons
def get_existing_tasks():
    """Retourne un dictionnaire des tâches existantes par titre"""
    existing_tasks = {}
    for task in tasklist.findall('task'):
        title_elem = task.find('title')
        if title_elem is not None and title_elem.text:
            # Vérifier si c'est une tâche de notre projet
            tags_elem = task.find('tags')
            if tags_elem is not None:
                for tag in tags_elem.findall('tag'):
                    # Chercher le tag RPG-IRC-Bot
                    tag_id = tag.get('id')
                    if tag_id:
                        # Trouver le nom du tag
                        for tag_elem in taglist.findall('tag'):
                            if tag_elem.get('id') == tag_id and tag_elem.get('name') == 'RPG-IRC-Bot':
                                existing_tasks[title_elem.text] = task
                                break
    return existing_tasks

existing_tasks = get_existing_tasks()
print(f"🔍 {len(existing_tasks)} tâches existantes du projet trouvées dans GTG")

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

print(f"✅ Tags configurés")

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

# Ajouter ou mettre à jour les tâches
print("🔄 Synchronisation des tâches...")
added_count = 0
updated_count = 0
skipped_count = 0

for task in todos:
    task_content = task['content']
    
    # Vérifier si la tâche existe déjà
    if task_content in existing_tasks:
        # Mettre à jour la tâche existante
        existing_task = existing_tasks[task_content]
        
        # Mettre à jour la date de modification
        dates_elem = existing_task.find('dates')
        if dates_elem is not None:
            modified_elem = dates_elem.find('modified')
            if modified_elem is not None:
                modified_elem.text = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')
        
        updated_count += 1
        print(f"   ✅ Mise à jour: {task_content}")
    else:
        # Ajouter une nouvelle tâche
        task_id = str(uuid.uuid4())
        
        new_task = ET.SubElement(tasklist, 'task', 
                               id=task_id, 
                               status='Active', 
                               uuid=task_id, 
                               recurring='False')
        
        # Ajouter les tags
        tags_element = ET.SubElement(new_task, 'tags')
        task_tags = get_tags_for_task(task_content)
        for tag_id in task_tags:
            ET.SubElement(tags_element, 'tag', id=tag_id)
        
        # Ajouter le titre
        title = ET.SubElement(new_task, 'title')
        title.text = task_content
        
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
        
        # Ajouter les sous-tâches (vide)
        ET.SubElement(new_task, 'subtasks')
        
        # Ajouter le contenu
        content = ET.SubElement(new_task, 'content')
        content.text = f"Task from RPG IRC Bot TODO.md\n\nPriority: {task['priority']}"
        
        added_count += 1
        print(f"   ➕ Ajoutée: {task_content}")

# Supprimer les tâches qui n'existent plus dans le TODO.md
print("🗑️  Nettoyage des tâches supprimées...")
deleted_count = 0

# Créer une liste des titres de tâches actuelles
current_task_titles = {task['content'] for task in todos}

# Parcourir toutes les tâches existantes pour trouver celles à supprimer
for task in tasklist.findall('task'):
    title_elem = task.find('title')
    if title_elem is not None and title_elem.text:
        task_title = title_elem.text
        
        # Vérifier si c'est une tâche de notre projet qui n'existe plus
        if task_title not in current_task_titles:
            tags_elem = task.find('tags')
            if tags_elem is not None:
                has_rpg_tag = False
                for tag in tags_elem.findall('tag'):
                    tag_id = tag.get('id')
                    if tag_id:
                        for tag_elem in taglist.findall('tag'):
                            if tag_elem.get('id') == tag_id and tag_elem.get('name') == 'RPG-IRC-Bot':
                                has_rpg_tag = True
                                break
                
                if has_rpg_tag:
                    tasklist.remove(task)
                    deleted_count += 1
                    print(f"   🗑️  Supprimée: {task_title}")

print(f"✅ Synchronisation terminée !")
print(f"📊 Résumé:")
print(f"   - Ajoutées: {added_count}")
print(f"   - Mises à jour: {updated_count}")
print(f"   - Supprimées: {deleted_count}")
print(f"   - Existantes inchangées: {skipped_count}")

# Formater le XML
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

# Écrire le fichier mis à jour
print("💾 Sauvegarde du fichier GTG mis à jour...")
with open(GTG_DATA_FILE, 'wb') as f:
    f.write(pretty_xml)

# Mettre à jour le hash de la dernière synchronisation
with open(LAST_SYNC_FILE, 'w') as f:
    f.write(file_hash(TODO_FILE))

print("✅ Synchronisation GTG terminée avec succès !")
print()
print("🎯 Prochaines étapes:")
print("1. Redémarrez GTG pour voir les changements")
print("2. Vérifiez les nouvelles tâches ajoutées")
print("3. Les tâches supprimées du TODO.md ont été retirées de GTG")
print()
print("📋 Pour une synchronisation automatique, vous pouvez:")
print("   - Créer un cron job: crontab -e")
print("   - Ajouter: */15 * * * * cd /home/jack-sparrow/rpg-irc-bot && python3 sync_todo_to_gtg.py")
print("   - Cela synchronisera GTG toutes les 15 minutes")