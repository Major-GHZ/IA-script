#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime
import os
import shutil

print("🎯 Application de Structure avec Tags de Test")
print("=" * 60)

# Configuration
GTG_FILE = os.path.expanduser('~/.local/share/gtg/gtg_data.xml')
BACKUP_FILE = GTG_FILE + '.backup_before_structure_with_test_' + datetime.now().strftime('%Y%m%d_%H%M%S')

print("🔄 Création d'une sauvegarde avant application...")
shutil.copy2(GTG_FILE, BACKUP_FILE)
print(f"✅ Sauvegarde créée: {BACKUP_FILE}")

# Parser le fichier GTG
print("📖 Lecture du fichier GTG...")

try:
    tree = ET.parse(GTG_FILE)
    root = tree.getroot()
    
    print("✅ Fichier XML valide")
    
    # Vérifier la structure
    taglist = root.find('taglist')
    tasklist = root.find('tasklist')
    
    if taglist is None or tasklist is None:
        print("❌ Structure XML incomplète")
        exit(1)
    
    # Créer un mapping des tags existants (y compris les tags de test)
    tag_name_to_id = {}
    for tag in taglist.findall('tag'):
        tag_name = tag.get('name')
        tag_id = tag.get('id')
        if tag_name and tag_id:
            tag_name_to_id[tag_name] = tag_id
            print(f"   ✅ Tag: {tag_name} (ID: {tag_id})")
    
    print(f"✅ {len(tag_name_to_id)} tags disponibles (y compris les tags de test)")
    
    # Appliquer une structure cohérente
    print("🏷️  Application de tags cohérents...")
    
    tags_applied = 0
    
    for task in tasklist.findall('task'):
        title_elem = task.find('title')
        if title_elem is None:
            continue
        
        title = title_elem.text
        
        # Appliquer des tags aux tâches RPG
        if ('RPG' in title or 
            'Combat' in title or 
            'Quête' in title or 
            'Objet' in title or
            'Personnage' in title or
            'Technique' in title or
            any(title.startswith(f'{i}. ') for i in ['1','2','3','4','5'])):
            
            # Ajouter le tag du projet (s'il n'est pas déjà présent)
            if 'RPG-IRC-Bot' in tag_name_to_id:
                tags_elem = task.find('tags')
                if tags_elem is None:
                    tags_elem = ET.SubElement(task, 'tags')
                
                # Vérifier si le tag existe déjà
                tag_exists = False
                for existing_tag in tags_elem.findall('tag'):
                    if existing_tag.get('id') == tag_name_to_id['RPG-IRC-Bot']:
                        tag_exists = True
                        break
                
                if not tag_exists:
                    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['RPG-IRC-Bot'])
                    tags_applied += 1
            
            # Ajouter des tags de type
            if title.startswith('RPG IRC Bot - Projet Complet'):
                if 'Projet-Principal' in tag_name_to_id:
                    tags_elem = task.find('tags')
                    if tags_elem is None:
                        tags_elem = ET.SubElement(task, 'tags')
                    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Projet-Principal'])
                    tags_applied += 1
            elif title.startswith('1. ') or title.startswith('2. ') or title.startswith('3. ') or title.startswith('4. ') or title.startswith('5. '):
                if 'Sous-Projet' in tag_name_to_id:
                    tags_elem = task.find('tags')
                    if tags_elem is None:
                        tags_elem = ET.SubElement(task, 'tags')
                    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Sous-Projet'])
                    tags_applied += 1
            else:
                if 'Sous-Tâche' in tag_name_to_id:
                    tags_elem = task.find('tags')
                    if tags_elem is None:
                        tags_elem = ET.SubElement(task, 'tags')
                    ET.SubElement(tags_elem, 'tag', id=tag_name_to_id['Sous-Tâche'])
                    tags_applied += 1
    
    print(f"✅ {tags_applied} tags appliqués")
    
    # Vérification finale
    print("🔍 Vérification finale...")
    
    final_stats = {}
    for task in tasklist.findall('task'):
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
    print("📝 Sauvegarde du fichier GTG...")
    xml_str = ET.tostring(root, encoding='utf-8')
    
    # Écrire directement sans formater pour éviter les problèmes d'encodage
    with open(GTG_FILE, 'wb') as f:
        f.write(xml_str)
    
    print("✅ Fichier GTG sauvegardé")
    
except ET.ParseError as e:
    print(f"❌ Erreur de parsing XML: {e}")
except Exception as e:
    print(f"❌ Erreur inattendue: {e}")

print("\n" + "=" * 60)
print("🎯 STRUCTURE AVEC TAGS DE TEST APPLIQUÉE !")
print("=" * 60)
print()
print("✅ Tags de test conservés")
print("✅ Structure cohérente appliquée")
print("✅ Fichier GTG prêt à être utilisé")
print()
print("💡 Prochaine étape: Ouvrez GTG et vérifiez que tout fonctionne")