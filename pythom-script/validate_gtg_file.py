#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import os
from datetime import datetime

print("🔍 Validation complète du fichier GTG")
print("=" * 50)

GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')

try:
    # Test 1: Vérifier que le fichier existe
    if not os.path.exists(GTG_FILE):
        print("❌ Fichier GTG introuvable")
        exit(1)
    
    print("✅ Fichier GTG trouvé")
    
    # Test 2: Vérifier les permissions
    if not os.access(GTG_FILE, os.R_OK):
        print("❌ Pas de permission de lecture sur le fichier")
        exit(1)
    
    print("✅ Permissions de lecture OK")
    
    # Test 3: Parser le XML
    tree = ET.parse(GTG_FILE)
    root = tree.getroot()
    
    print("✅ XML valide et parsable")
    
    # Test 4: Vérifier la structure de base
    expected_version = "0.6"
    xml_version = root.get('xmlVersion', '2')
    app_version = root.get('appVersion', 'unknown')
    
    print(f"📋 Versions: App={app_version}, XML={xml_version}")
    
    # Test 5: Vérifier les sections principales
    taglist = root.find('taglist')
    tasklist = root.find('tasklist')
    searchlist = root.find('searchlist')
    
    if taglist is None or tasklist is None or searchlist is None:
        print("❌ Structure XML incomplète")
        exit(1)
    
    print("✅ Structure XML complète")
    
    # Test 6: Compter les éléments
    tag_count = len(taglist.findall('tag'))
    task_count = len(tasklist.findall('task'))
    
    print(f"📊 Éléments: {tag_count} tags, {task_count} tâches")
    
    # Test 7: Vérifier les tâches du projet RPG-IRC-Bot
    rpg_tasks = []
    for task in tasklist.findall('task'):
        tags_elem = task.find('tags')
        if tags_elem is not None:
            for tag in tags_elem.findall('tag'):
                tag_id = tag.get('id')
                if tag_id:
                    # Trouver le nom du tag
                    for tag_elem in taglist.findall('tag'):
                        if tag_elem.get('id') == tag_id and tag_elem.get('name') == 'RPG-IRC-Bot':
                            rpg_tasks.append(task.find('title').text if task.find('title') is not None else 'Sans titre')
                            break
    
    print(f"🎮 Tâches RPG-IRC-Bot: {len(rpg_tasks)}")
    
    # Test 8: Vérifier les éléments requis pour chaque tâche
    print("🔍 Validation des éléments des tâches...")
    invalid_tasks = []
    
    for i, task in enumerate(tasklist.findall('task'), 1):
        # Vérifier les attributs requis
        if 'id' not in task.attrib or 'uuid' not in task.attrib:
            invalid_tasks.append(f"Tâche {i}: attributs manquants")
            continue
        
        # Vérifier les éléments enfants requis
        required_elements = ['title', 'status', 'dates', 'recurring', 'subtasks', 'tags']
        for elem_name in required_elements:
            if task.find(elem_name) is None:
                invalid_tasks.append(f"Tâche {i}: élément {elem_name} manquant")
                break
    
    if invalid_tasks:
        print("⚠️  Problèmes trouvés:")
        for problem in invalid_tasks[:5]:  # Afficher max 5 problèmes
            print(f"   - {problem}")
        if len(invalid_tasks) > 5:
            print(f"   - ... et {len(invalid_tasks) - 5} autres")
    else:
        print("✅ Toutes les tâches ont une structure valide")
    
    # Test 9: Vérifier les dates
    print("📅 Validation des dates...")
    date_errors = 0
    
    for task in tasklist.findall('task'):
        dates_elem = task.find('dates')
        if dates_elem is not None:
            added = dates_elem.find('added')
            modified = dates_elem.find('modified')
            
            if added is None or modified is None:
                date_errors += 1
            else:
                try:
                    # Vérifier que les dates sont valides
                    datetime.strptime(added.text, '%Y-%m-%d')
                    datetime.strptime(modified.text.split()[0], '%Y-%m-%d')
                except (ValueError, AttributeError):
                    date_errors += 1
    
    if date_errors > 0:
        print(f"⚠️  {date_errors} problèmes de dates trouvés")
    else:
        print("✅ Toutes les dates sont valides")
    
    print("\n" + "=" * 50)
    print("📋 Résumé de la validation:")
    print(f"   ✅ Fichier: {GTG_FILE}")
    print(f"   ✅ Taille: {os.path.getsize(GTG_FILE)} octets")
    print(f"   ✅ Structure: Valide")
    print(f"   ✅ Tâches: {task_count} ({len(rpg_tasks)} du projet)")
    print(f"   {'✅ Problèmes: Aucun' if not invalid_tasks and date_errors == 0 else f'⚠️  Problèmes: {len(invalid_tasks) + date_errors}'}")
    
    if not invalid_tasks and date_errors == 0:
        print("\n🎉 Le fichier GTG est parfaitement valide !")
        print("   Le problème pourrait venir d'ailleurs:")
        print("   - Permissions d'écriture")
        print("   - Verrouillage par une autre application")
        print("   - Problème de cache GTG")
    else:
        print("\n⚠️  Des problèmes ont été détectés dans le fichier.")
        print("   Souhaitez-vous que je crée un script de réparation ?")
        
except ET.ParseError as e:
    print(f"❌ Erreur de parsing XML: {e}")
    print("   Le fichier pourrait être corrompu.")
    print("   Souhaitez-vous que je tente de le réparer ?")
    
except Exception as e:
    print(f"❌ Erreur inattendue: {e}")
    print("   Type d'erreur: {type(e).__name__}")