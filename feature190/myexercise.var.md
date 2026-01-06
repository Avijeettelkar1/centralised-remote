# Exercise: Centralized Remote Logging with Ubuntu 24.04
Your goal is to configure a client machine to forward its authentication logs to a central log server.

1. Configure the remote server to listen for incoming logs on UDP port '{log_port}'.
2. Configure the client machine to forward all 'auth' logs to that server.
3. Verify that logs appear on the server in the file '/var/log/{log_filename}'.

# Variables
- log_port: [514, 10514, 20514]
- log_filename: ["remote_auth.log", "audit_secure.log"]
