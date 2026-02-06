#!/usr/bin/env python3

import os
import configparser
import shutil

print("🔧 Désactivation du plugin Hamster pour GTG")
print("=" * 50)

# Chemin du fichier de configuration GTG
GTG_CONFIG_DIR = os.path.expanduser('~/.config/gtg')
GTG_CONFIG_FILE = os.path.join(GTG_CONFIG_DIR, 'gtg.cfg')

# Créer le répertoire de configuration s'il n'existe pas
os.makedirs(GTG_CONFIG_DIR, exist_ok=True)

# Créer ou modifier le fichier de configuration
config = configparser.ConfigParser()

if os.path.exists(GTG_CONFIG_FILE):
    print("📖 Lecture de la configuration existante...")
    config.read(GTG_CONFIG_FILE)
else:
    print("📝 Création d'un nouveau fichier de configuration...")

# Désactiver le plugin Hamster
if not config.has_section('plugins'):
    config.add_section('plugins')

config.set('plugins', 'hamster', 'False')

# Sauvegarder la configuration
print("💾 Sauvegarde de la configuration...")
with open(GTG_CONFIG_FILE, 'w') as f:
    config.write(f)

print("✅ Configuration mise à jour avec succès !")
print()
print("🎯 Le plugin Hamster a été désactivé.")
print("   Redémarrez GTG pour voir si le problème est résolu.")
print()
print("📋 Si vous souhaitez réactiver Hamster plus tard:")
print("   1. Installez le service: sudo apt-get install hamster-applet")
print("   2. Modifiez le fichier: ~/.config/gtg/gtg.cfg")
print("   3. Changez 'hamster = False' en 'hamster = True'")
print()
print("🔄 Vous pouvez aussi désactiver d'autres plugins si nécessaire:")
print("   - evolution2: Intégration avec Evolution")
print("   - tomboy: Intégration avec Tomboy")
print("   - bugzilla: Intégration avec Bugzilla")