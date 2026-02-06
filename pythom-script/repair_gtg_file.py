#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
import os
import shutil
from datetime import datetime

print("🔧 Script de Réparation du Fichier GTG")
print("=" * 50)

GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_repair_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant réparation...")
shutil.copy2(GTG_FILE, BACKUP_FILE)
print(f"✅ Sauvegarde créée: {BACKUP_FILE}")

try:
    # Parser le fichier
    print("📖 Lecture du fichier GTG...")
    tree = ET.parse(GTG_FILE)
    root = tree.getroot()
    
    # Trouver les éléments
    tasklist = root.find('tasklist')
    
    if tasklist is None:
        print("❌ Impossible de trouver la tasklist")
        exit(1)
    
    print(f"🔍 Analyse de {len(tasklist.findall('task'))} tâches...")
    
    # Réparer chaque tâche
    repaired_count = 0
    date_fixed_count = 0
    
    for task in tasklist.findall('task'):
        # 1. Réparer l'élément status manquant
        status_elem = task.find('status')
        if status_elem is None:
            # Ajouter l'élément status
            ET.SubElement(task, 'status').text = 'Active'
            repaired_count += 1
        
        # 2. Réparer les dates
        dates_elem = task.find('dates')
        if dates_elem is not None:
            added = dates_elem.find('added')
            modified = dates_elem.find('modified')
            
            # Réparer la date added si nécessaire
            if added is None:
                ET.SubElement(dates_elem, 'added').text = datetime.now().strftime('%Y-%m-%d')
                date_fixed_count += 1
            elif not added.text:
                added.text = datetime.now().strftime('%Y-%m-%d')
                date_fixed_count += 1
            
            # Réparer la date modified si nécessaire
            if modified is None:
                ET.SubElement(dates_elem, 'modified').text = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')
                date_fixed_count += 1
            elif not modified.text:
                modified.text = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')
                date_fixed_count += 1
        else:
            # Créer l'élément dates complet
            dates_elem = ET.SubElement(task, 'dates')
            ET.SubElement(dates_elem, 'added').text = datetime.now().strftime('%Y-%m-%d')
            ET.SubElement(dates_elem, 'modified').text = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')
            date_fixed_count += 1
        
        # 3. Vérifier et réparer les autres éléments requis
        required_elements = ['title', 'recurring', 'subtasks', 'tags']
        for elem_name in required_elements:
            if task.find(elem_name) is None:
                if elem_name == 'title':
                    ET.SubElement(task, 'title').text = 'Untitled Task'
                elif elem_name == 'recurring':
                    recurring = ET.SubElement(task, 'recurring', enabled='false')
                    ET.SubElement(recurring, 'term').text = 'None'
                    ET.SubElement(recurring, 'updated_date').text = '9999-12-30'
                elif elem_name == 'subtasks':
                    ET.SubElement(task, 'subtasks')
                elif elem_name == 'tags':
                    ET.SubElement(task, 'tags')
                repaired_count += 1
    
    print(f"✅ Réparations effectuées: {repaired_count} éléments ajoutés, {date_fixed_count} dates corrigées")
    
    # Formater le XML
    print("📝 Formatage du fichier XML...")
    xml_str = ET.tostring(root, encoding='utf-8')
    dom = xml.dom.minidom.parseString(xml_str)
    pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')
    
    # Écrire le fichier réparé
    print("💾 Sauvegarde du fichier GTG réparé...")
    with open(GTG_FILE, 'wb') as f:
        f.write(pretty_xml)
    
    # Vérification finale
    print("🔍 Vérification du fichier réparé...")
    
    # Reparser pour vérifier
    tree = ET.parse(GTG_FILE)
    root = tree.getroot()
    tasklist = root.find('tasklist')
    
    invalid_after_repair = 0
    for task in tasklist.findall('task'):
        required = ['title', 'status', 'dates', 'recurring', 'subtasks', 'tags']
        for elem in required:
            if task.find(elem) is None:
                invalid_after_repair += 1
                break
    
    if invalid_after_repair == 0:
        print("🎉 Réparation réussie ! Toutes les tâches sont maintenant valides.")
        print(f"   - Tâches totales: {len(tasklist.findall('task'))}")
        print(f"   - Tâches invalides: 0")
    else:
        print(f"⚠️  Certaines tâches sont encore invalides: {invalid_after_repair}")
    
    print("\n🎯 Prochaines étapes:")
    print("1. Redémarrez GTG pour voir les tâches réparées")
    print("2. Toutes les tâches devraient maintenant être visibles")
    print("3. Si le problème persiste, vérifiez les permissions:")
    print(f"   chmod 644 {GTG_FILE}")
    
except ET.ParseError as e:
    print(f"❌ Erreur de parsing XML: {e}")
    print("   Le fichier pourrait être gravement corrompu.")
    print("   Vous pouvez restaurer la sauvegarde avec:")
    print(f"   cp {BACKUP_FILE} {GTG_FILE}")
    
except Exception as e:
    print(f"❌ Erreur inattendue: {e}")
    print("   Type d'erreur: {type(e).__name__}")
    print("   Vous pouvez restaurer la sauvegarde avec:")
    print(f"   cp {BACKUP_FILE} {GTG_FILE}")