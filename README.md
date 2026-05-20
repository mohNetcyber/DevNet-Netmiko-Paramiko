# DevNet - Network Automation Project 🚀

Projet d'automatisation réseau utilisant Python, Netmiko et Paramiko pour auditer, monitorer et configurer des équipements Cisco dans un environnement GNS3.

## 📋 Vue d'ensemble

Ce projet démontre les principes fondamentaux de l'automatisation réseau en utilisant:
- **Netmiko**: Bibliothèque SSH pour l'interaction avec les équipements Cisco
- **Paramiko**: Libérie SSH bas niveau pour la gestion de connexions
- **GNS3**: Environnement de simulation réseau
- **Python**: Langage de programmation pour l'automation

## 📁 Structure du projet

```
Projet_DevNet/
├── Scripts projet 1/          # Scripts d'audit, monitoring et configuration
│   ├── script1_audit.py       # Audit réseau sur un routeur
│   ├── script2_monitoring.py  # Monitoring continu des interfaces
│   ├── script3_config.py      # Application automatique de configurations
│   ├── audit_R1_*.txt         # Rapports d'audit générés
│   └── netmiko_debug.log      # Logs de debug Netmiko
│
├── Script projet 2/           # Scripts multi-routeurs et SSH
│   ├── script_netmiko.py      # Collecte info via Netmiko (multi-routeurs)
│   ├── script_paramiko.py     # Connexion SSH avec Paramiko
│   └── script3_netmiko.py     # Audit complet avec rapports JSON/TXT
│
├── projet 1/                  # Environnement GNS3 #1
│   ├── projet.gns3            # Fichier de configuration GNS3
│   └── project-files/         # Images et ressources du projet
│
├── projet 2/                  # Environnement GNS3 #2
│   ├── projet2.gns3           # Fichier de configuration GNS3
│   └── project-files/         # Images et ressources du projet
│
├── DevnNetVenv/               # Environnement virtuel Python
├── requirements.txt           # Dépendances Python
├── rapport_reseau_*.json      # Rapports d'audit en JSON
└── rapport_reseau_*.txt       # Rapports d'audit en texte
```

## 🛠️ Installation

### Prérequis
- Python 3.8+
- GNS3 (pour les simulations réseau)
- Routeurs Cisco simulés dans GNS3

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone <your-repo-url>
cd Projet_DevNet
```

2. **Créer un environnement virtuel**
```bash
python -m venv DevnNetVenv
# Windows
DevnNetVenv\Scripts\activate
# Linux/Mac
source DevnNetVenv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

## 📦 Dépendances

- **netmiko==4.6.0** - Automatisation SSH pour équipements réseau
- **paramiko==4.0.0** - Implémentation SSH pure Python
- **bcrypt==5.0.0** - Hachage sécurisé des mots de passe
- **cryptography** - Bibliothèque cryptographique
- **pyyaml** - Traitement des fichiers YAML
- **tabulate** - Formatage de données tabulaires
- **textfsm** - Analyse de sortie réseau
- **rich** - Formatage amélioré du terminal

## 🚀 Utilisation

### Projet 1 - Scripts de Base

#### 1. Audit Réseau
Collecte des informations sur un routeur unique (audit complet).
```bash
cd "Scripts projet 1"
python script1_audit.py
```
**Résultat**: Génère `audit_R1_YYYYMMDD_HHMMSS.txt`

#### 2. Monitoring en Continu
Surveille l'état des interfaces en temps réel (toutes les 10 secondes).
```bash
python script2_monitoring.py
# Ctrl+C pour arrêter
```

#### 3. Configuration Automatique
Applique automatiquement une configuration sur les interfaces.
```bash
python script3_config.py
```
**Actions**:
- Configure FastEthernet0/0 en interface WAN
- Configure FastEthernet1/0 avec IP 10.10.10.1/24
- Valide la configuration appliquée

### Projet 2 - Scripts Avancés

#### 1. Collection Multi-Routeurs (Netmiko)
```bash
cd "Script projet 2"
python script_netmiko.py
```
Collecte sur 3 routeurs:
- **R1** : 192.168.2.150
- **R2** : 192.168.2.160
- **R3** : 192.168.2.170

Collecte:
- Information de version
- État des interfaces
- Table de routage
- Utilisation CPU/Mémoire
- Voisins CDP
- Configuration running

#### 2. Connexion SSH (Paramiko)
```bash
python script_paramiko.py
```
Démontre une connexion SSH bas niveau avec gestion d'erreurs.

#### 3. Audit Complet Multi-Routeurs
```bash
python script3_netmiko.py
```
**Génère**:
- `rapport_reseau_YYYY-MM-DD_HH-MM-SS.txt` - Rapport lisible
- `rapport_reseau_YYYY-MM-DD_HH-MM-SS.json` - Données structurées

## 🔧 Configuration des Connexions

### Paramètres de connexion (Netmiko)

Tous les scripts utilisent cette configuration:

```python
ROUTEURS = [
    {
        "device_type": "cisco_ios",      # Type d'équipement
        "host": "192.168.2.150",         # Adresse IP du routeur
        "username": "moh",                # Nom d'utilisateur
        "password": "traore",             # Mot de passe
        "secret": "traore",               # Mot de passe enable
        "name": "R1"                      # Nom du routeur
    },
]
```

### Adapter les paramètres
Éditez la section `ROUTEURS` ou `device` de chaque script pour vos équipements:
- `host`: IP/Hostname de votre équipement
- `username`: Nom d'utilisateur SSH
- `password`: Mot de passe SSH
- `secret`: Mot de passe du mode enable (Cisco)

## 📊 Exemples de Sortie

### Rapport TXT (script3_netmiko.py)
```
======================================================================
 RAPPORT D'AUDIT RÉSEAU
 Généré le : 2026-04-16 19:40:41.123456
 Équipements audités : 3
======================================================================

##################################################################
# Équipement : R1 (192.168.2.150)
# Statut : OK
# Collecté le: 2026-04-16 19:40:45.654321
##################################################################

>>> VERSION <<<
----------------------------------------
Cisco IOS Software, C2900 Software...

>>> INTERFACES <<<
----------------------------------------
Interface              IP-Address      OK? Method Status
FastEthernet0/0        192.168.2.150   YES NVRAM  up   up
```

### Rapport JSON (script3_netmiko.py)
```json
{
  "date": "2026-04-16 19:40:41.123456",
  "equipements": [
    {
      "nom": "R1",
      "ip": "192.168.2.150",
      "statut": "OK",
      "timestamp": "2026-04-16 19:40:45.654321",
      "commandes": {
        "version": "Cisco IOS Software...",
        "interfaces": "Interface IP-Address...",
        ...
      }
    }
  ]
}
```

## 🎮 Environnements GNS3

Le projet inclut 2 environnements GNS3 préconfigurés:

- **Projet 1** (`projet 1/projet.gns3`): Configuration de base
- **Projet 2** (`projet 2/projet2.gns3`): Topologie avancée

### Pour lancer GNS3:
1. Ouvrir GNS3
2. File → Open Project
3. Sélectionner `projet 1/projet.gns3` ou `projet 2/projet2.gns3`
4. Démarrer les routeurs
5. Exécuter les scripts Python

## 🔍 Cas d'usage

### 1. **Audit réseau**
- Collecte automatique d'informations sur tous les routeurs
- Génération de rapports pour documentation
- Détection des changements de configuration

### 2. **Monitoring**
- Surveillance en temps réel de l'état des interfaces
- Alertes automatiques (extensible)
- Historique des performances

### 3. **Déploiement de configuration**
- Standardisation des configurations
- Déploiement en masse sur plusieurs équipements
- Validation post-déploiement

### 4. **Apprentissage DevNet**
- Comprendre les concepts de l'automatisation réseau
- Pratiquer avec Netmiko et Paramiko
- Intégration avec des workflows CI/CD

## 📚 Concepts clés abordés

| Concept | Script | Description |
|---------|--------|-------------|
| **Connexion SSH** | script1_audit.py | Établissement de session SSH avec ConnectHandler |
| **Exécution de commandes** | script1_audit.py | Envoi de commandes IOS et capture de sortie |
| **Gestion des rapports** | script3_netmiko.py | Génération de rapports TXT et JSON |
| **Monitoring continu** | script2_monitoring.py | Boucle de polling avec intervalle régulier |
| **Configuration multi-équipements** | script_netmiko.py | Déploiement de config sur 3 routeurs |
| **Gestion d'erreurs** | script_paramiko.py | Capture d'exceptions réseau |
| **Paramiko bas niveau** | script_paramiko.py | SSH sans abstraction |

## 🐛 Dépannage

### Erreur de connexion `Authentication Exception`
- Vérifier les identifiants (username/password/secret)
- S'assurer que SSH est activé sur l'équipement
- Tester la connectivité avec `ping <host>`

### Timeout de connexion
- Vérifier l'adresse IP/hostname
- Augmenter `timeout` dans la configuration
- Vérifier les règles firewall

### Erreur `Device not found in Netmiko`
- Vérifier que `device_type` est correct pour votre équipement
- `"cisco_ios"` pour Cisco IOS
- `"cisco_xr"` pour Cisco IOS XR

### GNS3 introuvable
- Installer GNS3 depuis [gns3.com](https://gns3.com)
- Importer les images Cisco IOS requises

## 📝 Améliorations futures

- [ ] Interface web Django/Flask pour visualisation
- [ ] Base de données pour historique des audits
- [ ] Alertes email/Slack sur changements
- [ ] Support multi-constructeurs (Juniper, Arista, etc.)
- [ ] Intégration avec Ansible
- [ ] Tests unitaires complets
- [ ] Documentation API



## 📞 Contact

- **Auteur**: Mohamed TRAORE
- **Email**: mohamedtraoresan@gmail.com
- **GitHub**: https://github.com/mohNetcyber

## 🔗 Ressources utiles

- [Netmiko Documentation](https://github.com/ktbyers/netmiko)
- [Paramiko Documentation](https://www.paramiko.org/)
- [Cisco IOS Commands](https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-software-releases/12-3/12356---show-commands-overview.html)
- [GNS3 Documentation](https://docs.gns3.com/)
- [Python Network Programming](https://www.oreilly.com/library/view/network-programming-with/9781449320775/)

---

**Dernière mise à jour**: Avril 2026  
**Version**: 1.0.0
