#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os
import shutil

print("🔍 Analyse et Tagging de Toutes les Tâches")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_full_tagging_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant analyse...")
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

print(f"✅ {len(tag_name_to_id)} tags disponibles dans GTG")

# Fonction pour ajouter un tag à une tâche
def add_tag_to_task(task_elem, tag_id):
    """Ajoute un tag à une tâche si ce n'est pas déjà fait"""
    tags_elem = task_elem.find('tags')
    if tags_elem is None:
        tags_elem = ET.SubElement(task_elem, 'tags')
    
    # Vérifier si le tag existe déjà
    for existing_tag in tags_elem.findall('tag'):
        if existing_tag.get('id') == tag_id:
            return False  # Tag déjà présent
    
    # Ajouter le nouveau tag
    ET.SubElement(tags_elem, 'tag', id=tag_id)
    return True

# Analyser toutes les tâches
print("🔍 Analyse de toutes les tâches...")

all_tasks = tasklist.findall('task')
tasks_with_tags = 0
tasks_without_tags = 0

for task in all_tasks:
    tags_elem = task.find('tags')
    if tags_elem is not None and tags_elem.findall('tag'):
        tasks_with_tags += 1
    else:
        tasks_without_tags += 1

print(f"📊 Statistiques initiales:")
print(f"   - Tâches totales: {len(all_tasks)}")
print(f"   - Tâches avec tags: {tasks_with_tags}")
print(f"   - Tâches sans tags: {tasks_without_tags}")

# Tagger les tâches sans tags
print("🏷️  Tagging des tâches sans tags...")

tags_assigned = 0

for task in all_tasks:
    # Vérifier si la tâche a déjà des tags
    tags_elem = task.find('tags')
    if tags_elem is not None and tags_elem.findall('tag'):
        continue  # Déjà taguée
    
    # Obtenir le titre de la tâche
    title_elem = task.find('title')
    if title_elem is None or not title_elem.text:
        continue
    
    title = title_elem.text
    
    # 1. Tag RPG-IRC-Bot pour les tâches liées au projet
    if ('RPG' in title or 
        'Combat' in title or 
        'Quête' in title or 
        'Objet' in title or
        'Personnage' in title or
        'Technique' in title or
        any(title.startswith(f'{i}. ') for i in ['1', '2', '3', '4', '5'])):
        
        if 'RPG-IRC-Bot' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['RPG-IRC-Bot']):
                tags_assigned += 1
        
        # 2. Déterminer le type de tâche
        if title.startswith('RPG IRC Bot - Projet Complet'):
            if 'Projet-Principal' in tag_name_to_id:
                if add_tag_to_task(task, tag_name_to_id['Projet-Principal']):
                    tags_assigned += 1
        
        elif any(title.startswith(f'{i}. ') for i in ['1', '2', '3', '4', '5']):
            if 'Sous-Projet' in tag_name_to_id:
                if add_tag_to_task(task, tag_name_to_id['Sous-Projet']):
                    tags_assigned += 1
            
            # Tag de système
            if title.startswith('1. '):  # Combat
                if 'Combat' in tag_name_to_id:
                    if add_tag_to_task(task, tag_name_to_id['Combat']):
                        tags_assigned += 1
            elif title.startswith('2. '):  # Quêtes
                if 'Gameplay' in tag_name_to_id:
                    if add_tag_to_task(task, tag_name_to_id['Gameplay']):
                        tags_assigned += 1
            elif title.startswith('3. '):  # Objets
                if 'Technical' in tag_name_to_id:
                    if add_tag_to_task(task, tag_name_to_id['Technical']):
                        tags_assigned += 1
            elif title.startswith('4. '):  # Personnages
                if 'Documentation' in tag_name_to_id:
                    if add_tag_to_task(task, tag_name_to_id['Documentation']):
                        tags_assigned += 1
            elif title.startswith('5. '):  # Technique
                if 'Refactoring' in tag_name_to_id:
                    if add_tag_to_task(task, tag_name_to_id['Refactoring']):
                        tags_assigned += 1
        
        else:
            if 'Sous-Tâche' in tag_name_to_id:
                if add_tag_to_task(task, tag_name_to_id['Sous-Tâche']):
                    tags_assigned += 1
    
    else:
        # Tâches non liées au projet RPG - ajouter un tag générique
        if 'to_pay' in tag_name_to_id and ('pay' in title.lower() or 'payer' in title.lower()):
            if add_tag_to_task(task, tag_name_to_id['to_pay']):
                tags_assigned += 1
        elif 'money' in tag_name_to_id and ('money' in title.lower() or 'argent' in title.lower()):
            if add_tag_to_task(task, tag_name_to_id['money']):
                tags_assigned += 1
        elif 'errands' in tag_name_to_id and ('errand' in title.lower() or 'course' in title.lower()):
            if add_tag_to_task(task, tag_name_to_id['errands']):
                tags_assigned += 1
        elif 'waitingfor' in tag_name_to_id and ('wait' in title.lower() or 'attente' in title.lower()):
            if add_tag_to_task(task, tag_name_to_id['waitingfor']):
                tags_assigned += 1

print(f"✅ {tags_assigned} tags assignés aux tâches sans tags")

# Vérification finale
print("🔍 Vérification finale...")

final_tasks_with_tags = 0
final_tasks_without_tags = 0

for task in all_tasks:
    tags_elem = task.find('tags')
    if tags_elem is not None and tags_elem.findall('tag'):
        final_tasks_with_tags += 1
    else:
        final_tasks_without_tags += 1

print(f"📊 Statistiques après tagging:")
print(f"   - Tâches avec tags: {final_tasks_with_tags}")
print(f"   - Tâches sans tags: {final_tasks_without_tags}")
print(f"   - Amélioration: {tasks_with_tags} → {final_tasks_with_tags} tâches avec tags")

# Sauvegarder le fichier
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 TAGGING COMPLET AVEC SUCCÈS !")
print("=" * 60)
print()
print("📊 Résumé:")
print(f"   - Tâches analysées: {len(all_tasks)}")
print(f"   - Tags assignés: {tags_assigned}")
print(f"   - Tâches sans tags restantes: {final_tasks_without_tags}")
print()
print("💡 Prochaines étapes:")
print("   1. Ouvrez GTG")
print("   2. Vérifiez que toutes les tâches ont maintenant des tags")
print("   3. Utilisez les filtres pour organiser votre travail")
print("   4. Les tâches restantes sans tags sont probablement des tâches système ou personnelles")
print()
print("✅ Toutes les tâches devraient maintenant être correctement taguées !")