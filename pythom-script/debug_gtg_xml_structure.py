#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os

print("🔍 Débogage de la Structure XML de GTG")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')

print("📖 Lecture du fichier GTG...")

try:
    tree = ET.parse(GTG_FILE)
    root = tree.getroot()
    
    print("✅ Fichier XML valide et parsable")
    
    # Vérifier la structure de base
    taglist = root.find('taglist')
    tasklist = root.find('tasklist')
    searchlist = root.find('searchlist')
    
    if taglist is None or tasklist is None or searchlist is None:
        print("❌ Structure XML incomplète")
    else:
        print("✅ Structure XML complète")
    
    # Analyser les tags
    print("\n📋 Tags disponibles:")
    for tag in taglist.findall('tag'):
        print(f"   - {tag.get('name')} (ID: {tag.get('id')})")
    
    # Analyser les tâches
    print(f"\n📋 Tâches ({len(tasklist.findall('task'))} totales):")
    
    tasks_with_tags = 0
    tasks_without_tags = 0
    invalid_tags = 0
    
    for task in tasklist.findall('task'):
        title_elem = task.find('title')
        if title_elem is not None:
            title = title_elem.text
            
            # Vérifier les tags
            tags_elem = task.find('tags')
            if tags_elem is not None:
                tags = tags_elem.findall('tag')
                if tags:
                    tasks_with_tags += 1
                    
                    # Vérifier que les tags ont des IDs valides
                    for tag in tags:
                        if tag.get('id') is None or tag.get('id') == '':
                            invalid_tags += 1
                            print(f"   ⚠️  Tâche '{title}' a un tag invalide")
                else:
                    tasks_without_tags += 1
                    print(f"   ℹ️  Tâche '{title}' n'a pas de tags")
            else:
                tasks_without_tags += 1
                print(f"   ℹ️  Tâche '{title}' n'a pas d'élément tags")
    
    print(f"\n📊 Statistiques:")
    print(f"   - Tâches avec tags: {tasks_with_tags}")
    print(f"   - Tâches sans tags: {tasks_without_tags}")
    print(f"   - Tags invalides: {invalid_tags}")
    
    # Vérifier la structure d'une tâche
    print("\n🔍 Structure d'une tâche exemple:")
    if len(tasklist.findall('task')) > 0:
        example_task = tasklist.findall('task')[0]
        print(f"   Titre: {example_task.find('title').text if example_task.find('title') is not None else 'Sans titre'}")
        
        # Vérifier la structure complète
        required_elements = ['title', 'status', 'dates', 'recurring', 'subtasks', 'tags']
        for elem in required_elements:
            if example_task.find(elem) is not None:
                print(f"   ✅ {elem}: présent")
            else:
                print(f"   ❌ {elem}: manquant")
    
    # Formater le XML pour vérification
    print("\n📝 Formatage du XML pour vérification...")
    xml_str = ET.tostring(root, encoding='utf-8')
    dom = xml.dom.minidom.parseString(xml_str)
    pretty_xml = dom.toprettyxml(indent="  ")
    
    # Sauvegarder dans un fichier pour vérification
    debug_file = 'gtg_structure_debug.xml'
    with open(debug_file, 'w') as f:
        f.write(pretty_xml.decode('utf-8'))
    
    print(f"✅ Structure sauvegardée dans {debug_file} pour vérification")
    
except ET.ParseError as e:
    print(f"❌ Erreur de parsing XML: {e}")
    print("   Le fichier pourrait être corrompu")
except Exception as e:
    print(f"❌ Erreur inattendue: {e}")

print("\n" + "=" * 60)
print("🎯 DÉBOGAGE TERMINÉ")
print("=" * 60)
print()
print("💡 Si des problèmes sont trouvés, vous pouvez:")
print("   1. Restaurer une sauvegarde")
print("   2. Corriger manuellement le fichier")
print("   3. Reconstruire la structure")