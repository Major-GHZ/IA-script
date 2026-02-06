#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os
import shutil

print("🎯 Tagging Spécifique d'une Tâche")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_specific_tagging_' + datetime.now().strftime('%Y%m%d_%H%M%S')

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

# Trouver et taguer la tâche spécifique
print("🔍 Recherche de la tâche spécifique...")

target_task = None
for task in tasklist.findall('task'):
    title_elem = task.find('title')
    if title_elem is not None and '1.1.1. Système d\'attaque/défense' in title_elem.text:
        target_task = task
        break

if target_task is None:
    print("❌ Tâche non trouvée")
    exit(1)

print(f"✅ Tâche trouvée: {target_task.find('title').text}")

# Tagger la tâche
print("🏷️  Tagging de la tâche...")

tags_assigned = 0

# Créer l'élément tags si nécessaire
tags_elem = target_task.find('tags')
if tags_elem is None:
    tags_elem = ET.SubElement(target_task, 'tags')

# Assigner les tags appropriés
if 'RPG-IRC-Bot' in tag_name_to_id:
    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['RPG-IRC-Bot'])
    tags_assigned += 1

if 'Sous-Tâche' in tag_name_to_id:
    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Sous-Tâche'])
    tags_assigned += 1

if 'Système:Combat' in tag_name_to_id:
    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Système:Combat'])
    tags_assigned += 1

if 'Priorité:Haute' in tag_name_to_id:
    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Priorité:Haute'])
    tags_assigned += 1

if 'État:À-Faire' in tag_name_to_id:
    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['État:À-Faire'])
    tags_assigned += 1

print(f"✅ {tags_assigned} tags assignés à la tâche")

# Vérification
print("🔍 Vérification...")

final_tags = []
tags_elem = target_task.find('tags')
if tags_elem is not None:
    for tag in tags_elem.findall('tag'):
        tag_id = tag.get('id')
        tag_name = 'Inconnu'
        for t in taglist.findall('tag'):
            if t.get('id') == tag_id:
                tag_name = t.get('name')
                break
        final_tags.append(tag_name)

print(f"Tags finaux: {', '.join(final_tags)}")

# Sauvegarder
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 TAGGING SPÉCIFIQUE TERMINÉ !")
print("=" * 60)
print()
print("✅ La tâche '1.1.1. Système d'attaque/défense' a maintenant les tags:")
print(f"   - {', '.join(final_tags)}")
print()
print("💡 Prochaine étape: Ouvrez GTG et vérifiez que les tags s'affichent correctement")