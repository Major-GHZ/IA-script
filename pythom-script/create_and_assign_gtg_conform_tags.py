#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import uuid
import os
import shutil

print("🎯 Création et Assignment de Tags Conformes GTG")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_conform_tagging_' + datetime.now().strftime('%Y%m%d_%H%M%S')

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

# Créer des tags conformes GTG avec des UUIDs valides
print("🏷️  Création de tags conformes GTG...")

# Tags existants (pour ne pas dupliquer)
existing_tags = {tag.get('name'): tag.get('id') for tag in taglist.findall('tag')}

# Tags à créer avec des UUIDs valides
tags_to_create = [
    ('RPG-IRC-Bot', 'Projet RPG IRC Bot complet'),
    ('Projet-Principal', 'Projet principal'),
    ('Sous-Projet', 'Sous-projet'),
    ('Sous-Tâche', 'Sous-tâche'),
    ('Système:Combat', 'Système de combat'),
    ('Système:Quêtes', 'Système de quêtes'),
    ('Système:Objets', 'Système d\'objets'),
    ('Système:Personnages', 'Système de personnages'),
    ('Système:Technique', 'Système technique'),
    ('Priorité:Haute', 'Priorité haute'),
    ('Priorité:Moyenne', 'Priorité moyenne'),
    ('Priorité:Basse', 'Priorité basse'),
    ('État:À-Faire', 'À faire'),
    ('État:En-Cours', 'En cours'),
    ('État:Terminé', 'Terminé')
]

new_tags = {}
for tag_name, tag_description in tags_to_create:
    if tag_name not in existing_tags:
        tag_id = str(uuid.uuid4())
        ET.SubElement(taglist, 'tag', id=tag_id, name=tag_name)
        new_tags[tag_name] = tag_id
        print(f"   ✅ Tag créé: {tag_name} (ID: {tag_id})")
    else:
        new_tags[tag_name] = existing_tags[tag_name]
        print(f"   ℹ️  Tag existant: {tag_name} (ID: {existing_tags[tag_name]})")

print(f"✅ {len(new_tags)} tags prêts à être utilisés")

# Fonction pour ajouter un tag à une tâche
def add_tag_to_task(task_elem, tag_id):
    tags_elem = task_elem.find('tags')
    if tags_elem is None:
        tags_elem = ET.SubElement(task_elem, 'tags')
    
    for existing_tag in tags_elem.findall('tag'):
        if existing_tag.get('id') == tag_id:
            return False
    
    ET.SubElement(tags_elem, 'tag', id=tag_id)
    return True

# Identifier et taguer les tâches RPG
print("🔍 Identification et tagging des tâches RPG...")

rpg_tasks = []
for task in tasklist.findall('task'):
    title_elem = task.find('title')
    if title_elem is None:
        continue
    
    title = title_elem.text
    
    # Critères RPG étendus
    is_rpg = (
        title.startswith('RPG IRC Bot') or
        title.startswith('1. ') or
        title.startswith('2. ') or
        title.startswith('3. ') or
        title.startswith('4. ') or
        title.startswith('5. ') or
        any(title.startswith(f'{i}.{j}. ') for i in ['1','2','3','4','5'] for j in ['1','2','3','4','5','6','7','8','9']) or
        any(keyword in title for keyword in [
            'Basic combat', 'Experience and', 'Spell casting', 'Unit test',
            'Implement basic', 'Add PVP', 'Create experience', 'Implement spell',
            'Add quest', 'Implement NPC', 'Create item', 'Add crafting',
            'Database', 'Web interface', 'Multi-server', 'Guild and',
            'Economy and', 'Persistent', 'Plugin system', 'Multi-channel',
            'Internationalization', 'Refactor', 'Standardize', 'Replace magic',
            'Improve error', 'Reduce tight', 'Add more abstraction',
            'Make configuration', 'Complete API', 'Architecture',
            'Configuration guide', 'Troubleshooting', 'User guide',
            'Command reference', 'Getting started', 'FAQ', 'Developer guide',
            'API documentation', 'Contribution guide', 'Installation guide',
            'Maintenance guide', 'Security guide', 'Add more character',
            'Create additional', 'Improve existing', 'Write unit',
            'Add more examples', 'Implement combat', 'Create inventory',
            'Improve logging', 'Performance optimization', 'Profile XML',
            'Analyze file', 'Monitor memory', 'Track IRC',
            'Implement caching', 'Add batch', 'Optimize connection',
            'Add async', 'Review input', 'Check authentication',
            'Analyze rate', 'Assess encryption', 'Add command rate',
            'Implement user', 'Enhance input', 'Secure configuration',
            'Add performance', 'Implement usage', 'Create error',
            'Develop health', 'Enhance command', 'Add interactive',
            'Create visual', 'Update dependencies', 'Clean up',
            'Update documentation'
        ])
    )
    
    if is_rpg:
        rpg_tasks.append(task)

print(f"✅ {len(rpg_tasks)} tâches RPG identifiées")

# Tagger les tâches
print("🏷️  Assignment des tags aux tâches RPG...")

tags_assigned = 0

for task in rpg_tasks:
    title_elem = task.find('title')
    if title_elem is None:
        continue
    
    title = title_elem.text
    
    # 1. Toujours ajouter RPG-IRC-Bot
    if 'RPG-IRC-Bot' in new_tags:
        if add_tag_to_task(task, new_tags['RPG-IRC-Bot']):
            tags_assigned += 1
    
    # 2. Déterminer le type et ajouter des tags spécifiques
    if title.startswith('RPG IRC Bot - Projet Complet'):
        if 'Projet-Principal' in new_tags:
            if add_tag_to_task(task, new_tags['Projet-Principal']):
                tags_assigned += 1
        if 'Priorité:Haute' in new_tags:
            if add_tag_to_task(task, new_tags['Priorité:Haute']):
                tags_assigned += 1
        if 'État:À-Faire' in new_tags:
            if add_tag_to_task(task, new_tags['État:À-Faire']):
                tags_assigned += 1
    
    elif title.startswith('1. '):
        if 'Sous-Projet' in new_tags:
            if add_tag_to_task(task, new_tags['Sous-Projet']):
                tags_assigned += 1
        if 'Système:Combat' in new_tags:
            if add_tag_to_task(task, new_tags['Système:Combat']):
                tags_assigned += 1
        if 'Priorité:Haute' in new_tags:
            if add_tag_to_task(task, new_tags['Priorité:Haute']):
                tags_assigned += 1
    
    elif title.startswith('2. '):
        if 'Sous-Projet' in new_tags:
            if add_tag_to_task(task, new_tags['Sous-Projet']):
                tags_assigned += 1
        if 'Système:Quêtes' in new_tags:
            if add_tag_to_task(task, new_tags['Système:Quêtes']):
                tags_assigned += 1
        if 'Priorité:Moyenne' in new_tags:
            if add_tag_to_task(task, new_tags['Priorité:Moyenne']):
                tags_assigned += 1
    
    elif title.startswith('3. '):
        if 'Sous-Projet' in new_tags:
            if add_tag_to_task(task, new_tags['Sous-Projet']):
                tags_assigned += 1
        if 'Système:Objets' in new_tags:
            if add_tag_to_task(task, new_tags['Système:Objets']):
                tags_assigned += 1
        if 'Priorité:Moyenne' in new_tags:
            if add_tag_to_task(task, new_tags['Priorité:Moyenne']):
                tags_assigned += 1
    
    elif title.startswith('4. '):
        if 'Sous-Projet' in new_tags:
            if add_tag_to_task(task, new_tags['Sous-Projet']):
                tags_assigned += 1
        if 'Système:Personnages' in new_tags:
            if add_tag_to_task(task, new_tags['Système:Personnages']):
                tags_assigned += 1
        if 'Priorité:Moyenne' in new_tags:
            if add_tag_to_task(task, new_tags['Priorité:Moyenne']):
                tags_assigned += 1
    
    elif title.startswith('5. '):
        if 'Sous-Projet' in new_tags:
            if add_tag_to_task(task, new_tags['Sous-Projet']):
                tags_assigned += 1
        if 'Système:Technique' in new_tags:
            if add_tag_to_task(task, new_tags['Système:Technique']):
                tags_assigned += 1
        if 'Priorité:Basse' in new_tags:
            if add_tag_to_task(task, new_tags['Priorité:Basse']):
                tags_assigned += 1
    
    else:
        # Sous-tâches
        if 'Sous-Tâche' in new_tags:
            if add_tag_to_task(task, new_tags['Sous-Tâche']):
                tags_assigned += 1
        if 'Priorité:Basse' in new_tags:
            if add_tag_to_task(task, new_tags['Priorité:Basse']):
                tags_assigned += 1
        if 'État:À-Faire' in new_tags:
            if add_tag_to_task(task, new_tags['État:À-Faire']):
                tags_assigned += 1

print(f"✅ {tags_assigned} tags assignés aux tâches RPG")

# Vérification finale
print("🔍 Vérification finale...")

rpg_with_tags = 0
for task in rpg_tasks:
    tags_elem = task.find('tags')
    if tags_elem is not None and tags_elem.findall('tag'):
        rpg_with_tags += 1

print(f"📊 Résultats finaux:")
print(f"   - Tâches RPG: {len(rpg_tasks)}")
print(f"   - Tâches RPG avec tags: {rpg_with_tags}")
print(f"   - Tags assignés: {tags_assigned}")
print(f"   - Moyenne: {tags_assigned/len(rpg_tasks):.1f} tags par tâche")

# Sauvegarder
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 CRÉATION ET ASSIGNMENT DE TAGS CONFORMES TERMINÉS !")
print("=" * 60)
print()
print("✅ Toutes les tâches RPG ont maintenant des tags conformes GTG !")
print("   - Tags créés avec des UUIDs valides")
print("   - Tags assignés selon une logique claire")
print("   - Format conforme aux attentes de GTG")
print()
print("💡 Prochaine étape: Ouvrez GTG et vérifiez que les tags s'affichent correctement")