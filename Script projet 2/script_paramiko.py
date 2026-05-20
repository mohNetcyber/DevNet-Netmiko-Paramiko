import paramiko
import time
import sys
# ── Paramètres de connexion ────────────────────────────────────
HOST = "192.168.2.150"
PORT = 22
USERNAME = "moh"
PASSWORD = "traore"
def connect_router(host, port, username, password):
    """Établit une connexion SSH et retourne le client."""
    print(f"[*] Connexion SSH vers {host}:{port}...")
    try:
        client = paramiko.SSHClient()
        # Accepter automatiquement les nouvelles clés d'hôte
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(
            hostname=host,
            port=port,
            username=username,
            password=password,
            look_for_keys=False, # Ne pas utiliser les clés SSH locales
            allow_agent=False, # Ne pas utiliser l'agent SSH
            timeout=10
        )
        print(f"[+] Connecté avec succès à {host}")
        return client
    except paramiko.AuthenticationException:
        print(f"[-] Erreur : Identifiants incorrects pour {host}")
        sys.exit(1)
    except Exception as e:
        print(f"[-] Erreur de connexion : {e}")
        sys.exit(1)

def send_command(client, command):
    """Envoie une commande et retourne la sortie."""
    print(f"[>] Envoi de la commande : {command}")
    stdin, stdout, stderr = client.exec_command(command)
    time.sleep(1) # Attendre l'exécution
    output = stdout.read().decode('utf-8')
    error = stderr.read().decode('utf-8')
    if error:
        print(f"[!] Erreur : {error}")
    return output

# ── Programme principal ────────────────────────────────────────
if __name__ == "__main__":
    # Commandes à exécuter
    commandes = [
    "show version",
    "show ip interface brief",
    "show running-config | include hostname",
    ]

    # Exécution des commandes
    for cmd in commandes:
        ssh_client = connect_router(HOST, PORT, USERNAME, PASSWORD)
        output = send_command(ssh_client, cmd)
        print(f"\n{'='*50}")
        print(f"Résultat de : {cmd}")
        print('='*50)
        print(output)
        
    # Fermeture propre de la connexion
    ssh_client.close()
    print("\n[+] Connexion fermée.")