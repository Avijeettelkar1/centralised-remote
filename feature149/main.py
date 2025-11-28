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
    
    if raw_key.startswith("ssh-rsa"):
        final_key = raw_key
    else:
        final_key = f"ssh-rsa {raw_key}"

    print("Connecting to server...")
    # Retry loop to allow server time to start
    for i in range(15):
        try:
            c = Connection(host=host, user=user, connect_kwargs={"password": password})
            c.run("echo Connection Success", hide=True)
            break
        except Exception:
            print(f"Waiting for SSH server... ({i+1}/15)")
            time.sleep(2)

    # 2. Setup SSH Key
    print("Setting up Authorized Keys...")
    # Create directory and empty file first to prevent grep errors
    c.run("mkdir -p ~/.ssh")
    c.run("touch ~/.ssh/authorized_keys") 
    c.run("chmod 700 ~/.ssh")
    c.run("chmod 600 ~/.ssh/authorized_keys")
    
    # Append key only if missing
    c.run(f'grep -q "{final_key}" ~/.ssh/authorized_keys || echo "{final_key}" >> ~/.ssh/authorized_keys')

    # 3. Configure Passwordless Sudo (Non-interactive method)
    print("Configuring Passwordless Sudo...")
    
    # We define a helper string to pipe the password into sudo
    # 'sudo -S' reads the password from standard input (echo)
    sudo_pipe = f"echo '{password}' | sudo -S "
    
    sudo_rule = "admin ALL=(ALL) NOPASSWD: ALL"
    
    # Use sh -c to write the file with root privileges
    c.run(f"{sudo_pipe} sh -c 'echo \"{sudo_rule}\" > /etc/sudoers.d/admin'")
    c.run(f"{sudo_pipe} chmod 440 /etc/sudoers.d/admin")

    # 4. Disable Password Authentication
    print("Disabling Password Authentication...")
    
    # Use sed to change the setting in place
    c.run(f"{sudo_pipe} sed -i 's/^#\\?PasswordAuthentication\\s\\+yes/PasswordAuthentication no/g' /etc/ssh/sshd_config")
    
    # Safety check: append if it wasn't there to replace
    c.run(f"{sudo_pipe} sh -c 'grep -q \"PasswordAuthentication no\" /etc/ssh/sshd_config || echo \"PasswordAuthentication no\" >> /etc/ssh/sshd_config'")

    # 5. Reload SSH Server
    print("Reloading SSH Server...")
    c.run(f"{sudo_pipe} service ssh reload")

    print("Task Completed.")

if __name__ == "__main__":
    main()
