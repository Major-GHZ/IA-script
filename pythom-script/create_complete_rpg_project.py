#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import uuid
import os
import shutil

print("🎮 Création d'un Projet RPG IRC Bot Complet")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_rpg_project_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant modification...")
shutil.copy2(GTG_FILE, BACKUP_FILE)
print(f"✅ Sauvegarde créée: {BACKUP_FILE}")

# Structure du projet RPG
rpg_project = {
    "title": "RPG IRC Bot - Projet Complet",
    "description": "Projet complet pour le développement du RPG IRC Bot avec sous-projets et sous-tâches",
    "subprojects": [
        {
            "title": "1. Système de Combat",
            "tasks": [
                {
                    "title": "1.1. Mécaniques de base",
                    "subtasks": [
                        "1.1.1. Système d'attaque/défense",
                        "1.1.2. Calcul des dégâts",
                        "1.1.3. Gestion de la santé/énergie",
                        "1.1.4. Conditions de victoire/défaite"
                    ]
                },
                {
                    "title": "1.2. Combat PVP",
                    "subtasks": [
                        "1.2.1. Système de duel",
                        "1.2.2. Équilibrage des classes",
                        "1.2.3. Arènes de combat",
                        "1.2.4. Classement PVP"
                    ]
                },
                {
                    "title": "1.3. Système de sorts",
                    "subtasks": [
                        "1.3.1. Gestion du mana",
                        "1.3.2. Temps de recharge",
                        "1.3.3. Effets spéciaux",
                        "1.3.4. Système de ciblage"
                    ]
                }
            ]
        },
        {
            "title": "2. Système de Quêtes",
            "tasks": [
                {
                    "title": "2.1. Création de quêtes",
                    "subtasks": [
                        "2.1.1. Éditeur de quêtes",
                        "2.1.2. Conditions de quête",
                        "2.1.3. Récompenses",
                        "2.1.4. Quêtes répétables"
                    ]
                },
                {
                    "title": "2.2. Suivi des quêtes",
                    "subtasks": [
                        "2.2.1. Journal de quêtes",
                        "2.2.2. Progression",
                        "2.2.3. Quêtes abandonnées",
                        "2.2.4. Historique"
                    ]
                }
            ]
        },
        {
            "title": "3. Système d'Objets",
            "tasks": [
                {
                    "title": "3.1. Types d'objets",
                    "subtasks": [
                        "3.1.1. Armes et armures",
                        "3.1.2. Potions et consommables",
                        "3.1.3. Objets de quête",
                        "3.1.4. Objets spéciaux"
                    ]
                },
                {
                    "title": "3.2. Inventaire",
                    "subtasks": [
                        "3.2.1. Gestion de l'inventaire",
                        "3.2.2. Limite de poids",
                        "3.2.3. Organisation",
                        "3.2.4. Recherche"
                    ]
                },
                {
                    "title": "3.3. Crafting",
                    "subtasks": [
                        "3.3.1. Recettes de craft",
                        "3.3.2. Stations de craft",
                        "3.3.3. Compétences de craft",
                        "3.3.4. Découverte de recettes"
                    ]
                }
            ]
        },
        {
            "title": "4. Système de Personnages",
            "tasks": [
                {
                    "title": "4.1. Création de personnages",
                    "subtasks": [
                        "4.1.1. Sélection de classe",
                        "4.1.2. Attribution d'attributs",
                        "4.1.3. Personnalisation",
                        "4.1.4. Historique"
                    ]
                },
                {
                    "title": "4.2. Progression",
                    "subtasks": [
                        "4.2.1. Système d'XP",
                        "4.2.2. Montée de niveau",
                        "4.2.3. Arbre de compétences",
                        "4.2.4. Spécialisations"
                    ]
                }
            ]
        },
        {
            "title": "5. Infrastructure Technique",
            "tasks": [
                {
                    "title": "5.1. Base de données",
                    "subtasks": [
                        "5.1.1. Migration XML vers SQLite",
                        "5.1.2. Optimisation",
                        "5.1.3. Sauvegardes",
                        "5.1.4. Cache"
                    ]
                },
                {
                    "title": "5.2. Interface Web",
                    "subtasks": [
                        "5.2.1. Dashboard admin",
                        "5.2.1. Gestion des personnages",
                        "5.2.3. Statistiques",
                        "5.2.4. Configuration"
                    ]
                }
            ]
        }
    ]
}

# Parser le fichier GTG existant
print("📖 Lecture du fichier GTG existant...")
tree = ET.parse(GTG_FILE)
root = tree.getroot()

taglist = root.find('taglist')
tasklist = root.find('tasklist')

if taglist is None or tasklist is None:
    print("❌ Structure GTG invalide")
    exit(1)

# Ajouter les tags nécessaires
def add_tag_if_not_exists(tag_name):
    for tag in taglist.findall('tag'):
        if tag.get('name') == tag_name:
            return tag.get('id')
    tag_id = str(uuid.uuid4())
    ET.SubElement(taglist, 'tag', id=tag_id, name=tag_name)
    return tag_id

# Tags pour l'organisation
rpg_tag = add_tag_if_not_exists('RPG-IRC-Bot')
main_project_tag = add_tag_if_not_exists('Projet-Principal')
subproject_tag = add_tag_if_not_exists('Sous-Projet')
subtask_tag = add_tag_if_not_exists('Sous-Tâche')

print("✅ Tags configurés pour l'organisation hiérarchique")

# Fonction pour créer une tâche
def create_task(title, description, parent_id=None, is_subtask=False):
    task_id = str(uuid.uuid4())
    
    task_elem = ET.SubElement(tasklist, 'task', 
                           id=task_id, 
                           status='Active', 
                           uuid=task_id, 
                           recurring='False')
    
    # Titre
    ET.SubElement(task_elem, 'title').text = title
    
    # Description
    content = ET.SubElement(task_elem, 'content')
    content.text = description
    
    # Dates
    dates = ET.SubElement(task_elem, 'dates')
    ET.SubElement(dates, 'added').text = datetime.now().strftime('%Y-%m-%d')
    ET.SubElement(dates, 'modified').text = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')
    
    # Recurring
    recurring = ET.SubElement(task_elem, 'recurring', enabled='false')
    ET.SubElement(recurring, 'term').text = 'None'
    ET.SubElement(recurring, 'updated_date').text = '9999-12-30'
    
    # Subtasks
    subtasks_elem = ET.SubElement(task_elem, 'subtasks')
    
    # Tags
    tags_elem = ET.SubElement(task_elem, 'tags')
    ET.SubElement(tags_elem, 'tag', id=rpg_tag)
    if is_subtask:
        ET.SubElement(tags_elem, 'tag', id=subtask_tag)
    elif parent_id:
        ET.SubElement(tags_elem, 'tag', id=subproject_tag)
    else:
        ET.SubElement(tags_elem, 'tag', id=main_project_tag)
    
    return task_id

print("🔄 Création de la structure du projet...")

# Créer le projet principal
main_project_id = create_task(
    rpg_project["title"],
    rpg_project["description"]
)

print(f"✅ Projet principal créé: {rpg_project['title']}")

# Créer les sous-projets et sous-tâches
total_tasks = 1  # Compter le projet principal

for subproject in rpg_project["subprojects"]:
    # Créer le sous-projet
    subproject_id = create_task(
        subproject["title"],
        f"Sous-projet: {subproject['title']}",
        parent_id=main_project_id
    )
    
    # Ajouter comme sous-tâche du projet principal
    main_task = tasklist.find(f'.//task[@id="{main_project_id}"]')
    if main_task is not None:
        subtasks = main_task.find('subtasks')
        ET.SubElement(subtasks, 'sub').text = subproject_id
    
    print(f"   ✅ Sous-projet créé: {subproject['title']}")
    
    for task in subproject["tasks"]:
        # Créer la tâche
        task_id = create_task(
            task["title"],
            f"Tâche: {task['title']}",
            parent_id=subproject_id
        )
        
        # Ajouter comme sous-tâche du sous-projet
        subproject_task = tasklist.find(f'.//task[@id="{subproject_id}"]')
        if subproject_task is not None:
            subtasks = subproject_task.find('subtasks')
            ET.SubElement(subtasks, 'sub').text = task_id
        
        print(f"      ✅ Tâche créée: {task['title']}")
        
        # Créer les sous-tâches
        for subtask in task["subtasks"]:
            subtask_id = create_task(
                subtask,
                f"Sous-tâche: {subtask}",
                parent_id=task_id,
                is_subtask=True
            )
            
            # Ajouter comme sous-tâche de la tâche
            task_elem = tasklist.find(f'.//task[@id="{task_id}"]')
            if task_elem is not None:
                subtasks = task_elem.find('subtasks')
                ET.SubElement(subtasks, 'sub').text = subtask_id
            
            print(f"         ✅ Sous-tâche créée: {subtask}")
            total_tasks += 1
        
        total_tasks += 1
    
    total_tasks += 1

print(f"\n🎉 Structure de projet complète créée !")
print(f"📊 Résumé:")
print(f"   - Projet principal: 1")
print(f"   - Sous-projets: {len(rpg_project['subprojects'])}")
print(f"   - Tâches totales: {total_tasks}")

# Formater et sauvegarder
print("📝 Formatage du fichier XML...")
xml_str = ET.tostring(root, encoding='utf-8')
dom = xml.dom.minidom.parseString(xml_str)
pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')

print("💾 Sauvegarde du fichier GTG mis à jour...")
with open(GTG_FILE, 'wb') as f:
    f.write(pretty_xml)

print("\n" + "=" * 60)
print("🎮 PROJET RPG IRC BOT CRÉÉ AVEC SUCCÈS !")
print("=" * 60)
print()
print("📋 Structure du projet:")
print(f"   {rpg_project['title']}")
for i, subproject in enumerate(rpg_project['subprojects'], 1):
    print(f"   ├── {subproject['title']}")
    for task in subproject['tasks']:
        print(f"   │   ├── {task['title']}")
        for subtask in task['subtasks']:
            print(f"   │   │   └── {subtask}")
print()
print("🎯 Comment utiliser ce projet dans GTG:")
print("   1. Ouvrez GTG")
print("   2. Filtrez par le tag 'RPG-IRC-Bot'")
print("   3. Développez le projet principal pour voir la hiérarchie")
print("   4. Utilisez les tags pour filtrer:")
print("      - 'Projet-Principal' pour le projet racine")
print("      - 'Sous-Projet' pour les sous-projets")
print("      - 'Sous-Tâche' pour les sous-tâches")
print()
print("💡 Conseils:")
print("   - Marquez les sous-tâches comme 'Done' lorsqu'elles sont terminées")
print("   - La tâche parente sera automatiquement marquée comme complète")
print("   - Utilisez les priorités pour organiser votre travail")
print("   - Ajoutez des dates d'échéance aux tâches importantes")
print()
print("✅ Votre projet RPG IRC Bot est prêt à être géré dans GTG !")