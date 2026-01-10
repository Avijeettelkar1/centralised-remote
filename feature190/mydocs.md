# Capstone 190: Centralized Remote Logging Infrastructure

## Overview
This exercise simulates a centralized logging infrastructure where application nodes forward their logs to a dedicated central log server. This is a critical component in modern distributed systems for security auditing, centralized debugging, and persistent monitoring.

## Rationale & New Technique
In a microservices or PaaS architecture, nodes are ephemeral. Accessing logs on individual nodes is inefficient and insecure. We use **rsyslog**, a powerful industry-standard logging daemon. 

**Why this is a "New Technique":** Rsyslog and remote network forwarding were not covered in the standard course modules. We implemented this on **Ubuntu 24.04**, managing the daemon directly without an init system (like systemd), which is essential for resource-restricted container environments.

## Solution Description
The solution consists of two isolated components communicating over a virtual network:
1.  **Client (Runner)**: Configured via `mysolution` to forward system logs to the remote server.
2.  **Server (Detached Service)**: A separate node configured to listen on a variable UDP/TCP port and write received logs to a persistent audit file.

`mycheck` verifies the setup by sending a unique randomized token and auditing the remote server's storage using `docker exec`, proving the network transport was successful without relying on shared volumes.

## Diagrams

### Component Diagram

```plantuml
@startuml
package "Client Node (Ubuntu 24.04)" {
  [Application/Logger] -> [Client Rsyslog] : Local Event
}

package "Detached Log Server" {
  [Server Rsyslog] -> [Log File] : Write to /var/log/
}

[Client Rsyslog] -[#blue]> [Server Rsyslog] : Forward via {RSYSLOG_PROTO}/{RSYSLOG_PORT}
@enduml
```

### Deployment Diagram

```plantuml
@startuml
node "Drone CI Pipeline" {
    [mysolution] as Script
    [mycheck] as Checker
    component "Client Container" as Client
}

node "Detached Infrastructure" {
    component "Service Container (Server)" as Server
    file "/var/log/remote_auth.log" as LogFile
}

Client -[#red]> Server : Network Transport
Checker ..> Server : Audits via 'docker exec'
Server -> LogFile : Persists Data
@enduml
```

## Variations & Fluidity
This exercise supports the following dynamic variations:

- **{RSYSLOG_PORT}**: Toggle between standard (514) and custom ports (10514).
- **{RSYSLOG_PROTO}**: Switch between UDP (High performance) and TCP (High reliability).
- **{SERVER_HOST}**: Supports dynamic hostname resolution for different service names.

## References & Citations
- **Rsyslog Documentation**: Used for module loading syntax (imudp/imtcp).
- **Ubuntu 24.04 Security**: Consulted for handling syslog user permissions in minimal images.
- **Gemini (AI Thought Partner)**: Consulted for Docker-specific rsyslog troubleshooting (disabling imklog) and creating the multi-node docker exec automation logic.
