#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import uuid
import os
import shutil

print("🔧 Correction des Tags Invalides dans GTG")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_invalid_tag_fix_' + datetime.now().strftime('%Y%m%d_%H%M%S')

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

print(f"✅ {len(tag_name_to_id)} tags valides disponibles")

# Vérifier et corriger les tags invalides
print("🔍 Recherche de tags invalides...")

invalid_tags_found = 0
tasks_with_invalid_tags = []

for task in tasklist.findall('task'):
    tags_elem = task.find('tags')
    if tags_elem is not None:
        for tag in tags_elem.findall('tag'):
            tag_id = tag.get('id')
            if tag_id is None or tag_id == '':
                invalid_tags_found += 1
                if task not in tasks_with_invalid_tags:
                    tasks_with_invalid_tags.append(task)

print(f"⚠️  {invalid_tags_found} tags invalides trouvés dans {len(tasks_with_invalid_tags)} tâches")

# Corriger les tags invalides
print("🔧 Correction des tags invalides...")

if tasks_with_invalid_tags:
    # Supprimer tous les tags invalides
    for task in tasks_with_invalid_tags:
        tags_elem = task.find('tags')
        if tags_elem is not None:
            # Supprimer les tags invalides
            valid_tags = []
            for tag in tags_elem.findall('tag'):
                if tag.get('id') is not None and tag.get('id') != '':
                    valid_tags.append(tag)
            
            # Remplacer les tags
            if valid_tags:
                # Conserver les tags valides
                for tag in tags_elem.findall('tag'):
                    tags_elem.remove(tag)
                for tag in valid_tags:
                    tags_elem.append(tag)
            else:
                # Supprimer l'élément tags s'il n'y a plus de tags valides
                task.remove(tags_elem)
    
    print(f"✅ Tags invalides supprimés")
    
    # Réassigner des tags valides aux tâches RPG
    print("🏷️  Réassignment de tags valides...")
    
    tags_reassigned = 0
    
    for task in tasks_with_invalid_tags:
        title_elem = task.find('title')
        if title_elem is None:
            continue
        
        title = title_elem.text
        
        # Réassigner des tags en fonction du titre
        if 'RPG' in title or any(title.startswith(f'{i}. ') for i in ['1','2','3','4','5']):
            # Tâche RPG - réassigner les tags appropriés
            if 'RPG-IRC-Bot' in tag_name_to_id:
                tags_elem = task.find('tags')
                if tags_elem is None:
                    tags_elem = ET.SubElement(task, 'tags')
                ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['RPG-IRC-Bot'])
                tags_reassigned += 1
            
            if title.startswith('1.1.1. Système d\'attaque/défense'):
                if 'Sous-Tâche' in tag_name_to_id:
                    tags_elem = task.find('tags')
                    if tags_elem is None:
                        tags_elem = ET.SubElement(task, 'tags')
                    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Sous-Tâche'])
                    tags_reassigned += 1
                if 'Système:Combat' in tag_name_to_id:
                    tags_elem = task.find('tags')
                    if tags_elem is None:
                        tags_elem = ET.SubElement(task, 'tags')
                    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Système:Combat'])
                    tags_reassigned += 1
    
    print(f"✅ {tags_reassigned} tags réassignés")

# Vérification finale
print("🔍 Vérification finale...")

final_invalid_tags = 0
for task in tasklist.findall('task'):
    tags_elem = task.find('tags')
    if tags_elem is not None:
        for tag in tags_elem.findall('tag'):
            if tag.get('id') is None or tag.get('id') == '':
                final_invalid_tags += 1

if final_invalid_tags == 0:
    print("✅ Plus aucun tag invalide !")
else:
    print(f"⚠️  {final_invalid_tags} tags invalides restants")

# Sauvegarder
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 CORRECTION DES TAGS INVALIDES TERMINÉE !")
print("=" * 60)
print()
print("✅ Les tags invalides ont été corrigés !")
print("   - Tags invalides supprimés")
print("   - Tags valides réassignés")
print("   - Format conforme GTG")
print()
print("💡 Prochaine étape: Ouvrez GTG et vérifiez que les tags s'affichent correctement")