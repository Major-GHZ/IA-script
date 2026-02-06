#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os
import shutil

print("🎯 Amélioration de l'Organisation GTG")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_enhancement_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant amélioration...")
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

# Fonction pour ajouter un tag
def add_tag_if_not_exists(tag_name):
    for tag in taglist.findall('tag'):
        if tag.get('name') == tag_name:
            return tag.get('id')
    
    # Générer un UUID simple (GTG utilise des UUIDs, mais pour simplifier)
    import uuid
    tag_id = str(uuid.uuid4())
    ET.SubElement(taglist, 'tag', id=tag_id, name=tag_name)
    return tag_id

# Ajouter des tags spécifiques par système
print("🏷️  Ajout de tags spécifiques...")

# Tags par système
combat_tag = add_tag_if_not_exists('Système:Combat')
quest_tag = add_tag_if_not_exists('Système:Quêtes')
item_tag = add_tag_if_not_exists('Système:Objets')
character_tag = add_tag_if_not_exists('Système:Personnages')
technical_tag = add_tag_if_not_exists('Système:Technique')

# Tags par priorité de développement
priority_high_tag = add_tag_if_not_exists('Priorité:Haute')
priority_medium_tag = add_tag_if_not_exists('Priorité:Moyenne')
priority_low_tag = add_tag_if_not_exists('Priorité:Basse')

# Tags par état
todo_tag = add_tag_if_not_exists('État:À-Faire')
in_progress_tag = add_tag_if_not_exists('État:En-Cours')
done_tag = add_tag_if_not_exists('État:Terminé')

print("✅ Tags spécifiques ajoutés")

# Fonction pour ajouter un tag à une tâche
def add_tag_to_task(task_elem, tag_id):
    tags_elem = task_elem.find('tags')
    if tags_elem is None:
        tags_elem = ET.SubElement(task_elem, 'tags')
    
    # Vérifier si le tag existe déjà
    for tag in tags_elem.findall('tag'):
        if tag.get('id') == tag_id:
            return False  # Tag déjà présent
    
    ET.SubElement(tags_elem, 'tag', id=tag_id)
    return True

# Améliorer chaque tâche avec des tags spécifiques
print("🔧 Amélioration des tâches avec des tags spécifiques...")

enhanced_count = 0

for task in tasklist.findall('task'):
    title_elem = task.find('title')
    if title_elem is None or not title_elem.text:
        continue
    
    title = title_elem.text.lower()
    
    # Ajouter des tags par système
    if any(keyword in title for keyword in ['combat', 'pvp', 'sort', 'mana', 'dégât']):
        if add_tag_to_task(task, combat_tag):
            enhanced_count += 1
    
    elif any(keyword in title for keyword in ['quête', 'récompense', 'journal']):
        if add_tag_to_task(task, quest_tag):
            enhanced_count += 1
    
    elif any(keyword in title for keyword in ['objet', 'inventaire', 'craft', 'arme', 'armure', 'potion']):
        if add_tag_to_task(task, item_tag):
            enhanced_count += 1
    
    elif any(keyword in title for keyword in ['personnage', 'classe', 'niveau', 'xp', 'compétence']):
        if add_tag_to_task(task, character_tag):
            enhanced_count += 1
    
    elif any(keyword in title for keyword in ['base de données', 'sqlite', 'interface', 'web', 'technique', 'migration']):
        if add_tag_to_task(task, technical_tag):
            enhanced_count += 1
    
    # Ajouter des tags par priorité (basé sur l'importance perçue)
    # Les systèmes de base ont une priorité plus élevée
    if any(keyword in title for keyword in ['mécanique de base', 'système d\'attaque', 'gestion de la santé', 
                                           'création de personnages', 'progression', 'base de données']):
        if add_tag_to_task(task, priority_high_tag):
            enhanced_count += 1
    
    elif any(keyword in title for keyword in ['pvp', 'quête', 'inventaire', 'crafting', 'interface web']):
        if add_tag_to_task(task, priority_medium_tag):
            enhanced_count += 1
    
    else:
        if add_tag_to_task(task, priority_low_tag):
            enhanced_count += 1
    
    # Ajouter le tag À-Faire par défaut
    if add_tag_to_task(task, todo_tag):
        enhanced_count += 1

print(f"✅ {enhanced_count} tags ajoutés aux tâches")

# Vérifier la hiérarchie
print("🔍 Vérification de la hiérarchie...")

hierarchy_issues = []
parent_map = {}

# Créer une carte des parents
for task in tasklist.findall('task'):
    task_id = task.get('id')
    subtasks_elem = task.find('subtasks')
    if subtasks_elem is not None:
        for sub in subtasks_elem.findall('sub'):
            if sub.text:
                parent_map[sub.text] = task_id

# Vérifier que chaque tâche a un parent valide si nécessaire
for task in tasklist.findall('task'):
    task_id = task.get('id')
    
    # Vérifier si cette tâche est une sous-tâche de quelqu'un
    is_subtask = task_id in parent_map.values()
    
    # Vérifier que les sous-tâches référencées existent
    subtasks_elem = task.find('subtasks')
    if subtasks_elem is not None:
        for sub in subtasks_elem.findall('sub'):
            if sub.text and sub.text not in [t.get('id') for t in tasklist.findall('task')]:
                hierarchy_issues.append(f"Tâche {task_id} référence une sous-tâche inexistante: {sub.text}")

if hierarchy_issues:
    print(f"⚠️  {len(hierarchy_issues)} problèmes de hiérarchie trouvés:")
    for issue in hierarchy_issues[:5]:
        print(f"   - {issue}")
else:
    print("✅ Hiérarchie valide - pas de problèmes détectés")

# Sauvegarder le fichier amélioré
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG amélioré...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎯 ORGANISATION GTG AMÉLIORÉE AVEC SUCCÈS !")
print("=" * 60)
print()
print("🏷️  Nouveaux Tags Disponibles:")
print("   📋 Par Système:")
print("      - Système:Combat")
print("      - Système:Quêtes")
print("      - Système:Objets")
print("      - Système:Personnages")
print("      - Système:Technique")
print()
print("   🎯 Par Priorité:")
print("      - Priorité:Haute")
print("      - Priorité:Moyenne")
print("      - Priorité:Basse")
print()
print("   📅 Par État:")
print("      - État:À-Faire")
print("      - État:En-Cours")
print("      - État:Terminé")
print()
print("💡 Comment utiliser les nouveaux tags:")
print("   1. Ouvrez GTG")
print("   2. Utilisez la barre de recherche pour filtrer par tag")
print("   3. Exemples de filtres:")
print("      - 'Système:Combat' pour voir toutes les tâches de combat")
print("      - 'Priorité:Haute' pour les tâches urgentes")
print("      - 'État:À-Faire' pour les tâches non commencées")
print()
print("   4. Combinez les tags pour des filtres précis:")
print("      - 'Système:Combat' + 'Priorité:Haute'")
print("      - 'Système:Technique' + 'État:En-Cours'")
print()
print("🎯 Conseils d'organisation:")
print("   - Utilisez les tags de système pour vous concentrer sur un module")
print("   - Triez par priorité pour savoir quoi faire ensuite")
print("   - Mettez à jour l'état des tâches au fur et à mesure")
print("   - Ajoutez des dates d'échéance aux tâches prioritaires")
print()
print("✅ Votre organisation GTG est maintenant optimisée pour une productivité maximale !")
print("   Redémarrez GTG pour voir les améliorations.")