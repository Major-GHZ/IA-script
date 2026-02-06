#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os
import shutil

print("🎯 Analyse et Application de Tags Cohérents")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_consistent_tags_' + datetime.now().strftime('%Y%m%d_%H%M%S')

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

# Créer un mapping des tags existants
tag_name_to_id = {}
for tag in taglist.findall('tag'):
    tag_name = tag.get('name')
    tag_id = tag.get('id')
    if tag_name and tag_id:
        tag_name_to_id[tag_name] = tag_id

print(f"✅ {len(tag_name_to_id)} tags disponibles")

# Analyser les tags existants
print("🔍 Analyse des tags existants...")

# Identifier les tags de test (commencent par @)
test_tags = {name: tid for name, tid in tag_name_to_id.items() if name.startswith('@')}
print(f"✅ {len(test_tags)} tags de test trouvés")

# Analyser les tâches
print("📋 Analyse des tâches...")

all_tasks = tasklist.findall('task')
tasks_with_tags = 0
total_tags = 0

for task in all_tasks:
    tags_elem = task.find('tags')
    if tags_elem is not None:
        tag_count = len(tags_elem.findall('tag'))
        if tag_count > 0:
            tasks_with_tags += 1
            total_tags += tag_count

print(f"📊 Statistiques initiales:")
print(f"   - Tâches totales: {len(all_tasks)}")
print(f"   - Tâches avec tags: {tasks_with_tags}")
print(f"   - Tags totaux: {total_tags}")

# Appliquer une structure cohérente
print("🏷️  Application de tags cohérents...")

# Définir une structure de tags cohérente
tag_structure = {
    'RPG-IRC-Bot': {
        'Projet-Principal': ['@Projet-Principal', '@Type:Fonctionnalité', '@Version:0.1', '@Priorité:Haute', '@État:À-Faire'],
        'Sous-Projet': ['@Sous-Projet', '@Type:Fonctionnalité', '@Priorité:Haute', '@État:À-Faire'],
        'Sous-Tâche': ['@Sous-Tâche', '@Priorité:Moyenne', '@État:À-Faire']
    }
}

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

# Appliquer la structure cohérente
tags_applied = 0

for task in all_tasks:
    title_elem = task.find('title')
    if title_elem is None:
        continue
    
    title = title_elem.text
    
    # Appliquer la structure aux tâches RPG
    if ('RPG' in title or 
        'Combat' in title or 
        'Quête' in title or 
        'Objet' in title or
        'Personnage' in title or
        'Technique' in title or
        any(title.startswith(f'{i}. ') for i in ['1','2','3','4','5'])):
        
        # Toujours ajouter le tag du projet
        if '@RPG-IRC-Bot' in test_tags:
            if add_tag_to_task(task, test_tags['@RPG-IRC-Bot']):
                tags_applied += 1
        
        # Appliquer la structure en fonction du type
        if title.startswith('RPG IRC Bot - Projet Complet'):
            for tag_name in tag_structure['RPG-IRC-Bot']['Projet-Principal']:
                if tag_name in test_tags:
                    if add_tag_to_task(task, test_tags[tag_name]):
                        tags_applied += 1
        
        elif title.startswith('1. ') or title.startswith('2. ') or title.startswith('3. ') or title.startswith('4. ') or title.startswith('5. '):
            for tag_name in tag_structure['RPG-IRC-Bot']['Sous-Projet']:
                if tag_name in test_tags:
                    if add_tag_to_task(task, test_tags[tag_name]):
                        tags_applied += 1
        
        else:
            for tag_name in tag_structure['RPG-IRC-Bot']['Sous-Tâche']:
                if tag_name in test_tags:
                    if add_tag_to_task(task, test_tags[tag_name]):
                        tags_applied += 1

print(f"✅ {tags_applied} tags appliqués")

# Vérification finale
print("🔍 Vérification finale...")

final_stats = {}
for task in all_tasks:
    tags_elem = task.find('tags')
    if tags_elem is not None:
        tag_count = len(tags_elem.findall('tag'))
        if tag_count > 0:
            if tag_count not in final_stats:
                final_stats[tag_count] = 0
            final_stats[tag_count] += 1

print("📊 Statistiques finales:")
for count, tasks in sorted(final_stats.items()):
    print(f"   - {tasks} tâches avec {count} tags")

# Sauvegarder
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 APPLICATION DE TAGS COHÉRENTS TERMINÉE !")
print("=" * 60)
print()
print("✅ Structure de tags cohérente appliquée")
print("   - Tags de test identifiés et utilisés")
print("   - Structure cohérente appliquée")
print("   - Format conforme aux attentes")
print()
print("💡 Prochaine étape: Ouvrez GTG et vérifiez l'organisation")