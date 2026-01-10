# Rsyslog Centralized Logging Exercise Documentation

## Overview
This exercise simulates a centralized logging infrastructure where application nodes forward their logs to a dedicated central log server. This is a critical component in modern distributed systems for auditing, debugging, and security monitoring.

## Rationale
In a microservices or distributed architecture, accessing logs on individual nodes is inefficient and insecure. Centralized logging aggregates logs in one place. We use **rsyslog**, a powerful and standard logging daemon for Linux systems.

## Solution Description
The solution consists of two main components:
1.  **Client (Runner)**: Configured to forward all system logs (`*.*`) to a remote server.
2.  **Server (Detached Service)**: Configured to listen on UDP/TCP port 514 and write received logs to a file.

We use `mysolution` to configure the client dynamically based on environment variables (Host, Port, Protocol). `mycheck` verifies the setup by sending a tagged message and checking if it appears on the server's storage (accessed via a shared Docker volume).

## Diagrams

### Component Diagram

```plantuml
@startuml
package "Client Node" {
  [Application]
  [Rsyslog Daemon] as ClientRsyslog
}

package "Log Server" {
  [Rsyslog Daemon] as ServerRsyslog
  database "Log Files" as Logs
}

[Application] --> ClientRsyslog : Local Log (syslog)
ClientRsyslog -> ServerRsyslog : Forward over UDP/TCP
ServerRsyslog --> Logs : Write to Disk
@enduml
```

### Deployment Diagram

```plantuml
@startuml
node "CI/CD Pipeline Host" {
    artifact "Docker Socket" as Sock
}

node "Execute Container (Client)" {
    component "mysolution" as Script
    component "rsyslog" as C_Rsyslog
}

node "Service Container (Server)" {
    component "rsyslog" as S_Rsyslog
    file "/var/log/syslog" as LogFile
}

Script ..> C_Rsyslog : Configures
C_Rsyslog --> S_Rsyslog : Network (Port 514)
S_Rsyslog ..> LogFile : Writes

note bottom of LogFile
  Shared Volume mounted at
  /mnt/server_logs in Client
end note
@enduml
```

## References
- **Rsyslog Documentation**: https://www.rsyslog.com/doc/
- **Docker Documentation**: https://docs.docker.com/
- **PlantUML**: https://plantuml.com/
- Generated with the assistance of an AI Coding Assistant.
