#!/usr/bin/env python3

import os
import subprocess
import sys

print("🔧 Désactivation du Plugin Hamster (Niveau Système)")
print("=" * 50)

# Chemins des fichiers du plugin Hamster
HAMSTER_PLUGIN_FILE = '/usr/lib/python3/dist-packages/GTG/plugins/hamster.gtg-plugin'
HAMSTER_DIR = '/usr/lib/python3/dist-packages/GTG/plugins/hamster'

print("📋 Ce script nécessite des droits administrateur (sudo)")
print("   pour désactiver le plugin Hamster au niveau système.")
print()

# Vérifier si les fichiers existent
plugin_exists = os.path.exists(HAMSTER_PLUGIN_FILE)
dir_exists = os.path.exists(HAMSTER_DIR)

if not plugin_exists and not dir_exists:
    print("ℹ️  Le plugin Hamster n'est pas installé sur ce système")
    sys.exit(0)

print("🔍 Fichiers du plugin Hamster trouvés:")
if plugin_exists:
    print(f"   - {HAMSTER_PLUGIN_FILE}")
if dir_exists:
    print(f"   - {HAMSTER_DIR}")

print()
print("🎯 Actions proposées:")
if plugin_exists:
    print(f"   1. Renommer {HAMSTER_PLUGIN_FILE} en .disabled")
if dir_exists:
    print(f"   2. Renommer {HAMSTER_DIR} en hamster.disabled")

print()
print("⚠️  Ce script va exécuter les commandes suivantes avec sudo:")
commands = []
if plugin_exists:
    commands.append(f"mv {HAMSTER_PLUGIN_FILE} {HAMSTER_PLUGIN_FILE}.disabled")
if dir_exists:
    commands.append(f"mv {HAMSTER_DIR} {HAMSTER_DIR}.disabled")

for cmd in commands:
    print(f"   sudo {cmd}")

print()
print("📋 Pour exécuter ces commandes, vous avez deux options:")
print("   1. Exécutez ce script avec: sudo python3 disable_hamster_system.py")
print("   2. Copiez-collez les commandes ci-dessus et exécutez-les avec sudo")
print()

# Si l'utilisateur a exécuté avec sudo
if os.geteuid() == 0:
    print("✅ Script exécuté avec les droits root - Désactivation en cours...")
    
    try:
        if plugin_exists:
            os.rename(HAMSTER_PLUGIN_FILE, HAMSTER_PLUGIN_FILE + '.disabled')
            print(f"✅ Fichier renommé: {HAMSTER_PLUGIN_FILE}.disabled")
        
        if dir_exists:
            os.rename(HAMSTER_DIR, HAMSTER_DIR + '.disabled')
            print(f"✅ Dossier renommé: {HAMSTER_DIR}.disabled")
        
        print()
        print("🎉 Plugin Hamster désactivé avec succès !")
        print("   Vous pouvez maintenant lancer GTG normalement.")
        print()
        print("📋 Pour réactiver Hamster plus tard:")
        if plugin_exists:
            print(f"   sudo mv {HAMSTER_PLUGIN_FILE}.disabled {HAMSTER_PLUGIN_FILE}")
        if dir_exists:
            print(f"   sudo mv {HAMSTER_DIR}.disabled {HAMSTER_DIR}")
        
    except Exception as e:
        print(f"❌ Erreur lors de la désactivation: {e}")
        print("   Vous pouvez essayer de le faire manuellement avec les commandes ci-dessus")
else:
    print("ℹ️  Ce script doit être exécuté avec sudo pour fonctionner")
    print("   Exécutez: sudo python3 disable_hamster_system.py")