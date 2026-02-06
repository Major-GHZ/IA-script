#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os
import shutil

print("🔧 Correction de l'Assignation des Tags dans GTG")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_tag_fix_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant correction...")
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

# Vérifier que nos tags existent
required_tags = [
    'RPG-IRC-Bot', 'Projet-Principal', 'Sous-Projet', 'Sous-Tâche',
    'Combat', 'Gameplay', 'Technical', 'Documentation', 'Refactoring'
]

missing_tags = [tag for tag in required_tags if tag not in tag_name_to_id]
if missing_tags:
    print(f"⚠️  Tags manquants: {missing_tags}")
else:
    print("✅ Tous les tags requis sont présents")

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

# Trouver toutes les tâches du projet RPG
print("🔍 Recherche des tâches du projet RPG...")

rpg_tasks = []
for task in tasklist.findall('task'):
    title_elem = task.find('title')
    if title_elem is not None and title_elem.text:
        title = title_elem.text
        # Vérifier si c'est une tâche de notre projet
        if ('RPG' in title or 
            'Combat' in title or 
            'Quête' in title or 
            'Objet' in title or
            'Personnage' in title or
            'Technique' in title or
            '1.' in title or '2.' in title or '3.' in title or '4.' in title or '5.' in title):
            rpg_tasks.append(task)

print(f"✅ {len(rpg_tasks)} tâches du projet RPG trouvées")

# Assigner les tags appropriés à chaque tâche
print("🏷️  Assignment des tags aux tâches...")

tags_assigned = 0

for task in rpg_tasks:
    title_elem = task.find('title')
    if title_elem is None:
        continue
    
    title = title_elem.text
    
    # 1. Toujours ajouter le tag RPG-IRC-Bot
    if 'RPG-IRC-Bot' in tag_name_to_id:
        if add_tag_to_task(task, tag_name_to_id['RPG-IRC-Bot']):
            tags_assigned += 1
    
    # 2. Déterminer le type de tâche et ajouter les tags appropriés
    if title.startswith('RPG IRC Bot - Projet Complet'):
        # Projet principal
        if 'Projet-Principal' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Projet-Principal']):
                tags_assigned += 1
    
    elif any(title.startswith(f'{i}. ') for i in ['1', '2', '3', '4', '5']):
        # Sous-projet
        if 'Sous-Projet' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Projet']):
                tags_assigned += 1
        
        # Ajouter le tag de système approprié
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
        # Tâche ou sous-tâche
        if 'Sous-Tâche' in tag_name_to_id:
            if add_tag_to_task(task, tag_name_to_id['Sous-Tâche']):
                tags_assigned += 1

print(f"✅ {tags_assigned} tags assignés aux tâches")

# Sauvegarder le fichier corrigé
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG corrigé...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 ASSIGNATION DES TAGS CORRIGÉE AVEC SUCCÈS !")
print("=" * 60)
print()
print("📋 Résumé des corrections:")
print(f"   - Tâches RPG analysées: {len(rpg_tasks)}")
print(f"   - Tags assignés: {tags_assigned}")
print(f"   - Tags par tâche: {tags_assigned/len(rpg_tasks):.1f} en moyenne")
print()
print("💡 Comment vérifier dans GTG:")
print("   1. Ouvrez GTG")
print("   2. Filtrez par le tag 'RPG-IRC-Bot'")
print("   3. Sélectionnez une tâche")
print("   4. Vérifiez que les tags apparaissent dans les détails")
print("   5. Utilisez les filtres pour voir les différentes catégories")
print()
print("🎯 Si les tags n'apparaissent toujours pas:")
print("   1. Redémarrez GTG complètement")
print("   2. Vérifiez que vous utilisez la dernière version")
print("   3. Essayez de créer une nouvelle tâche manuellement pour voir si les tags fonctionnent")
print()
print("✅ Les tags devraient maintenant être correctement assignés et visibles dans GTG !")