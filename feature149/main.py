import time
from fabric import Connection

def main():
    # --- Configuration ---
    host = "server.local"
    user = "admin"
    password = "admin"
    pub_key_file = "public_key.pub"

    # 1. Read and Format the Public Key
    with open(pub_key_file, "r") as f:
        raw_key = f.read().strip()
    
    # Ensure ssh-rsa prefix is present
    if raw_key.startswith("ssh-rsa"):
        final_key = raw_key
    else:
        final_key = f"ssh-rsa {raw_key}"

    print("Connecting to server...")
    
    # 2. Connect to the server with retry loop
    for i in range(10):
        try:
            c = Connection(host=host, user=user, connect_kwargs={"password": password})
            c.run("echo Connection Success", hide=True)
            break
        except Exception:
            print(f"Waiting for SSH server... ({i+1}/10)")
            time.sleep(3)

    # 3. Setup SSH Key
    print("Setting up Authorized Keys...")
    c.run("mkdir -p ~/.ssh")
    c.run("chmod 700 ~/.ssh")
    
    # Safely append key if not present
    c.run(f'grep -q "{final_key}" ~/.ssh/authorized_keys || echo "{final_key}" >> ~/.ssh/authorized_keys')
    c.run("chmod 600 ~/.ssh/authorized_keys")

    # 4. Configure Passwordless Sudo
    print("Configuring Passwordless Sudo...")
    sudo_rule = "admin ALL=(ALL) NOPASSWD: ALL"
    # Write to a separate file to avoid messing up main sudoers
    c.sudo(f'echo "{sudo_rule}" | tee /etc/sudoers.d/admin', password=password)
    c.sudo("chmod 440 /etc/sudoers.d/admin", password=password)

    # 5. Disable Password Authentication in SSHD
    print("Disabling Password Authentication...")
    
    # Robust Strategy: 
    # 1. Uncomment and set existing 'yes' to 'no'
    c.sudo("sed -i 's/#PasswordAuthentication yes/PasswordAuthentication no/g' /etc/ssh/sshd_config", password=password)
    # 2. Change any active 'yes' to 'no'
    c.sudo("sed -i 's/PasswordAuthentication yes/PasswordAuthentication no/g' /etc/ssh/sshd_config", password=password)
    
    # 3. Ensure 'PasswordAuthentication no' is definitely in the file (append if missing)
    c.sudo("grep -q 'PasswordAuthentication no' /etc/ssh/sshd_config || echo 'PasswordAuthentication no' >> /etc/ssh/sshd_config", password=password)

    # 6. Reload SSH Server
    print("Reloading SSH Server...")
    c.sudo("service ssh reload", password=password)

    print("Task Completed.")

if __name__ == "__main__":
    main()
