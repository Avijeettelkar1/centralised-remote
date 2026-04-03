import time
import paramiko
import sys
import os

# SERVER INFO
HOST = os.environ.get("SSH_HOST", "server.local")
PORT = int(os.environ.get("SSH_PORT", "22"))
USER = os.environ.get("SSH_USER", "admin")
PASSWORD = os.environ.get("SSH_PASSWORD", "admin")

PUBLIC_KEY_FILE = os.environ.get("SSH_PUB_KEY", "public_key.pub")
AUTHORIZED_KEYS_DIR = "/home/" + USER + "/.ssh" if USER != "root" else "/root/.ssh"
AUTHORIZED_KEYS_FILE = f"{AUTHORIZED_KEYS_DIR}/authorized_keys"

def ensure_key_format(pub):
    pub = pub.strip()
    if not pub.startswith("ssh-rsa "):
        return "ssh-rsa " + pub
    return pub

def main():
    # Read the public key
    with open(PUBLIC_KEY_FILE, "r") as f:
        pubkey = ensure_key_format(f.read())

    # 1️⃣ FIRST LOGIN USING PASSWORD
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    print("Connecting using password...")
    for _ in range(10):      # retry until SSH server is ready
        try:
            ssh.connect(HOST, port=PORT, username=USER, password=PASSWORD)
            break
        except Exception:
            time.sleep(2)
    else:
        print("FAILED: Cannot connect via password")
        sys.exit(1)

    print("Connected.")

    # 2️⃣ SETUP ~/.ssh
    ssh.exec_command(f"mkdir -p {AUTHORIZED_KEYS_DIR}")
    ssh.exec_command(f"chmod 700 {AUTHORIZED_KEYS_DIR}")

    # 3️⃣ WRITE PUBLIC KEY INTO authorized_keys
    ssh.exec_command(f'echo "{pubkey}" > {AUTHORIZED_KEYS_FILE}')
    ssh.exec_command(f"chmod 600 {AUTHORIZED_KEYS_FILE}")

    print("Public key installed.")

    # 4️⃣ ENABLE PASSWORDLESS SUDO
    ssh.exec_command(f'echo "{USER} ALL=(ALL) NOPASSWD:ALL" | sudo tee /etc/sudoers.d/{USER}')

    print("Passwordless sudo enabled.")

    # 5️⃣ DISABLE PASSWORD LOGIN IN SSHD
    ssh.exec_command('sudo sed -i "s/^#PasswordAuthentication yes/PasswordAuthentication no/" /etc/ssh/sshd_config')
    ssh.exec_command('sudo sed -i "s/^PasswordAuthentication yes/PasswordAuthentication no/" /etc/ssh/sshd_config')
    ssh.exec_command('sudo sed -i "s/^PasswordAuthentication no/PasswordAuthentication no/" /etc/ssh/sshd_config')

    ssh.exec_command("sudo systemctl reload sshd")
    print("Password login disabled.")

    ssh.close()
    print("DONE.")

if __name__ == "__main__":
    main()
