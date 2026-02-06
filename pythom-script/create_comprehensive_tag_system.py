#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import uuid
import os
import shutil

print("🎯 Création d'un Système de Tags Complet pour GTG")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_comprehensive_tags_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant modification...")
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

# Créer un système de tags complet avec catégories
print("🏷️  Création du système de tags complet...")

# Tags existants
existing_tags = {tag.get('name'): tag.get('id') for tag in taglist.findall('tag')}

# Catégories de tags avec descriptions
tag_categories = {
    'Projet': [
        ('@RPG-IRC-Bot', 'Projet RPG IRC Bot'),
        ('@Projet-Principal', 'Projet principal'),
        ('@Sous-Projet', 'Sous-projet'),
        ('@Sous-Tâche', 'Sous-tâche'),
    ],
    'Système': [
        ('@Système:Combat', 'Système de combat'),
        ('@Système:Quêtes', 'Système de quêtes'),
        ('@Système:Objets', 'Système d\'objets'),
        ('@Système:Personnages', 'Système de personnages'),
        ('@Système:Technique', 'Système technique'),
        ('@Système:Documentation', 'Système de documentation'),
    ],
    'Priorité': [
        ('@Priorité:Haute', 'Priorité haute'),
        ('@Priorité:Moyenne', 'Priorité moyenne'),
        ('@Priorité:Basse', 'Priorité basse'),
    ],
    'État': [
        ('@État:À-Faire', 'À faire'),
        ('@État:En-Cours', 'En cours'),
        ('@État:Terminé', 'Terminé'),
        ('@État:Bloqué', 'Bloqué'),
    ],
    'Type': [
        ('@Type:Fonctionnalité', 'Fonctionnalité'),
        ('@Type:Amélioration', 'Amélioration'),
        ('@Type:Bug', 'Bug'),
        ('@Type:Documentation', 'Documentation'),
        ('@Type:Refactoring', 'Refactoring'),
    ],
    'Version': [
        ('@Version:0.1', 'Version 0.1 - Base'),
        ('@Version:0.2', 'Version 0.2 - Combat'),
        ('@Version:0.3', 'Version 0.3 - Quêtes'),
        ('@Version:0.4', 'Version 0.4 - Objets'),
        ('@Version:1.0', 'Version 1.0 - Complète'),
    ]
}

# Créer les tags avec des UUIDs valides
new_tags = {}
for category, tags in tag_categories.items():
    for tag_name, tag_description in tags:
        if tag_name not in existing_tags:
            tag_id = str(uuid.uuid4())
            ET.SubElement(taglist, 'tag', id=tag_id, name=tag_name)
            new_tags[tag_name] = tag_id
            print(f"   ✅ Tag créé: {tag_name} (ID: {tag_id})")
        else:
            new_tags[tag_name] = existing_tags[tag_name]
            print(f"   ℹ️  Tag existant: {tag_name} (ID: {existing_tags[tag_name]})")

print(f"✅ {len(new_tags)} tags prêts dans {len(tag_categories)} catégories")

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

# Identifier et taguer toutes les tâches
print("🔍 Identification et tagging de toutes les tâches...")

all_tasks = tasklist.findall('task')
tasks_tagged = 0
total_tags_assigned = 0

for task in all_tasks:
    title_elem = task.find('title')
    if title_elem is None:
        continue
    
    title = title_elem.text
    
    # 1. Toujours ajouter le tag du projet pour les tâches RPG
    if ('RPG' in title or 
        'Combat' in title or 
        'Quête' in title or 
        'Objet' in title or
        'Personnage' in title or
        'Technique' in title or
        any(title.startswith(f'{i}. ') for i in ['1','2','3','4','5'])):
        
        # Tag projet
        if '@RPG-IRC-Bot' in new_tags:
            if add_tag_to_task(task, new_tags['@RPG-IRC-Bot']):
                total_tags_assigned += 1
        
        # Déterminer le type
        if title.startswith('RPG IRC Bot - Projet Complet'):
            if '@Projet-Principal' in new_tags:
                if add_tag_to_task(task, new_tags['@Projet-Principal']):
                    total_tags_assigned += 1
            if '@Type:Fonctionnalité' in new_tags:
                if add_tag_to_task(task, new_tags['@Type:Fonctionnalité']):
                    total_tags_assigned += 1
            if '@Version:0.1' in new_tags:
                if add_tag_to_task(task, new_tags['@Version:0.1']):
                    total_tags_assigned += 1
            if '@Priorité:Haute' in new_tags:
                if add_tag_to_task(task, new_tags['@Priorité:Haute']):
                    total_tags_assigned += 1
            if '@État:À-Faire' in new_tags:
                if add_tag_to_task(task, new_tags['@État:À-Faire']):
                    total_tags_assigned += 1
        
        elif title.startswith('1. '):
            if '@Sous-Projet' in new_tags:
                if add_tag_to_task(task, new_tags['@Sous-Projet']):
                    total_tags_assigned += 1
            if '@Système:Combat' in new_tags:
                if add_tag_to_task(task, new_tags['@Système:Combat']):
                    total_tags_assigned += 1
            if '@Type:Fonctionnalité' in new_tags:
                if add_tag_to_task(task, new_tags['@Type:Fonctionnalité']):
                    total_tags_assigned += 1
            if '@Version:0.2' in new_tags:
                if add_tag_to_task(task, new_tags['@Version:0.2']):
                    total_tags_assigned += 1
            if '@Priorité:Haute' in new_tags:
                if add_tag_to_task(task, new_tags['@Priorité:Haute']):
                    total_tags_assigned += 1
        
        elif title.startswith('2. '):
            if '@Sous-Projet' in new_tags:
                if add_tag_to_task(task, new_tags['@Sous-Projet']):
                    total_tags_assigned += 1
            if '@Système:Quêtes' in new_tags:
                if add_tag_to_task(task, new_tags['@Système:Quêtes']):
                    total_tags_assigned += 1
            if '@Type:Fonctionnalité' in new_tags:
                if add_tag_to_task(task, new_tags['@Type:Fonctionnalité']):
                    total_tags_assigned += 1
            if '@Version:0.3' in new_tags:
                if add_tag_to_task(task, new_tags['@Version:0.3']):
                    total_tags_assigned += 1
            if '@Priorité:Moyenne' in new_tags:
                if add_tag_to_task(task, new_tags['@Priorité:Moyenne']):
                    total_tags_assigned += 1
        
        elif title.startswith('3. '):
            if '@Sous-Projet' in new_tags:
                if add_tag_to_task(task, new_tags['@Sous-Projet']):
                    total_tags_assigned += 1
            if '@Système:Objets' in new_tags:
                if add_tag_to_task(task, new_tags['@Système:Objets']):
                    total_tags_assigned += 1
            if '@Type:Fonctionnalité' in new_tags:
                if add_tag_to_task(task, new_tags['@Type:Fonctionnalité']):
                    total_tags_assigned += 1
            if '@Version:0.4' in new_tags:
                if add_tag_to_task(task, new_tags['@Version:0.4']):
                    total_tags_assigned += 1
            if '@Priorité:Moyenne' in new_tags:
                if add_tag_to_task(task, new_tags['@Priorité:Moyenne']):
                    total_tags_assigned += 1
        
        elif title.startswith('4. '):
            if '@Sous-Projet' in new_tags:
                if add_tag_to_task(task, new_tags['@Sous-Projet']):
                    total_tags_assigned += 1
            if '@Système:Personnages' in new_tags:
                if add_tag_to_task(task, new_tags['@Système:Personnages']):
                    total_tags_assigned += 1
            if '@Type:Fonctionnalité' in new_tags:
                if add_tag_to_task(task, new_tags['@Type:Fonctionnalité']):
                    total_tags_assigned += 1
            if '@Version:0.3' in new_tags:
                if add_tag_to_task(task, new_tags['@Version:0.3']):
                    total_tags_assigned += 1
            if '@Priorité:Moyenne' in new_tags:
                if add_tag_to_task(task, new_tags['@Priorité:Moyenne']):
                    total_tags_assigned += 1
        
        elif title.startswith('5. '):
            if '@Sous-Projet' in new_tags:
                if add_tag_to_task(task, new_tags['@Sous-Projet']):
                    total_tags_assigned += 1
            if '@Système:Technique' in new_tags:
                if add_tag_to_task(task, new_tags['@Système:Technique']):
                    total_tags_assigned += 1
            if '@Type:Amélioration' in new_tags:
                if add_tag_to_task(task, new_tags['@Type:Amélioration']):
                    total_tags_assigned += 1
            if '@Version:1.0' in new_tags:
                if add_tag_to_task(task, new_tags['@Version:1.0']):
                    total_tags_assigned += 1
            if '@Priorité:Basse' in new_tags:
                if add_tag_to_task(task, new_tags['@Priorité:Basse']):
                    total_tags_assigned += 1
        
        else:
            # Sous-tâches
            if '@Sous-Tâche' in new_tags:
                if add_tag_to_task(task, new_tags['@Sous-Tâche']):
                    total_tags_assigned += 1
            if '@Priorité:Basse' in new_tags:
                if add_tag_to_task(task, new_tags['@Priorité:Basse']):
                    total_tags_assigned += 1
            if '@État:À-Faire' in new_tags:
                if add_tag_to_task(task, new_tags['@État:À-Faire']):
                    total_tags_assigned += 1
        
        tasks_tagged += 1

print(f"✅ {total_tags_assigned} tags assignés à {tasks_tagged} tâches")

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
print("🎯 SYSTÈME DE TAGS COMPLET CRÉÉ AVEC SUCCÈS !")
print("=" * 60)
print()
print("📋 Catégories de tags créées:")
for category, tags in tag_categories.items():
    print(f"   - {category}: {len(tags)} tags")
print()
print(f"✅ {len(new_tags)} tags totaux disponibles")
print(f"✅ {total_tags_assigned} tags assignés à {tasks_tagged} tâches")
print()
print("💡 Utilisation dans GTG:")
print("   - Filtrez par @Projet pour voir les projets")
print("   - Utilisez @Système: pour filtrer par module")
print("   - Triez par @Priorité: pour organiser votre travail")
print("   - Suivez avec @État: pour suivre la progression")
print("   - Combinez les filtres pour des recherches précises")
print()
print("🎯 Votre organisation GTG est maintenant complète et professionnelle !")