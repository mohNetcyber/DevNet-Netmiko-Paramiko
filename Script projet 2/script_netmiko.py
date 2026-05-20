from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, AuthenticationException

# ── Définition des équipements ─────────────────────────────────
ROUTEURS = [
    {
        "device_type": "cisco_ios",
        "host": "192.168.2.150",
        "username": "moh",
        "password": "traore",
        "secret": "treore", # Mot de passe enable
        "name": "R1",
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.2.160",
        "username": "moh",
        "password": "traore",
        "secret": "treore",
        "name": "R2",
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.2.170",
        "username": "moh",
        "password": "traore",
        "secret": "treore",
        "name": "R3",
    },
]

# ── Commandes de configuration à appliquer ─────────────────────
# Ces commandes seront appliquées à TOUS les routeurs
CONFIG_COMMANDS = [
    "interface loopback 0",
    "description Loopback-configure-par-Python",
    "no shutdown",
    "exit",
    "logging buffered 10000",
    "service timestamps log datetime msec",
    "ip http server",
    "no ip http server", # Désactiver HTTP pour la sécurité
]
def configurer_routeur(routeur_info):
    """Se connecte à un routeur et applique la configuration."""
    nom = routeur_info.pop('name') # Extraire le nom (pas un paramètre Netmiko)
    print(f"\n{'='*55}")
    print(f" Connexion à {nom} ({routeur_info['host']})...")
    print(f"{'='*55}")
    try:
        with ConnectHandler(**routeur_info) as connexion:
            # Passer en mode privilegié (enable)
            connexion.enable()
            print(f" [{nom}] Mode enable activé")

            # Afficher le prompt actuel
            prompt = connexion.find_prompt()
            print(f" [{nom}] Prompt : {prompt}")

            # Envoyer les commandes de configuration
            print(f" [{nom}] Application de la configuration...")
            sortie = connexion.send_config_set(CONFIG_COMMANDS)
            print(sortie)

            # Configurer une IP spécifique sur loopback (différente par routeur)
            derniere_octet = routeur_info['host'].split('.')[-1]
            loopback_ip = f"10.0.0.{derniere_octet}"
            cmd_ip = [
                "interface loopback 0",
                f"ip address {loopback_ip} 255.255.255.255",
            ]
            connexion.send_config_set(cmd_ip)
            print(f" [{nom}] IP Loopback configurée : {loopback_ip}/32")
            
            # Sauvegarder la configuration
            connexion.save_config()
            print(f" [{nom}] Configuration sauvegardée")
        return {'routeur': nom, 'statut': 'SUCCÈS', 'ip': routeur_info['host']}
    except AuthenticationException:
        print(f" [{nom}] ERREUR : Authentification échouée")
        return {'routeur': nom, 'statut': 'ERREUR AUTH', 'ip': routeur_info['host']}
    except NetmikoTimeoutException:
        print(f" [{nom}] ERREUR : Timeout de connexion")
        return {'routeur': nom, 'statut': 'TIMEOUT', 'ip': routeur_info['host']}
    except Exception as e:
        print(f" [{nom}] ERREUR : {e}")
        return {'routeur': nom, 'statut': f'ERREUR: {e}', 'ip': routeur_info['host']}
    
# ── Programme principal ────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print(" DÉMARRAGE : Configuration automatique des routeurs")
    print("=" * 55)
    resultats = []
    for routeur in ROUTEURS:
        res = configurer_routeur(routeur.copy())
        resultats.append(res)
        
    # Résumé final
    print("\n" + "="*55)
    print(" RÉSUMÉ DE LA CONFIGURATION")
    print("="*55)

    for r in resultats:
        icone = "[OK]" if r['statut'] == 'SUCCÈS' else "[!!]"
        print(f" {icone} {r['routeur']} ({r['ip']}) : {r['statut']}")