# Capstone 190: Centralized Logging Rationale

## Use Case
Centralizing logs is vital for security auditing in PaaS environments. We automate `rsyslog` to demonstrate cross-node communication.

## Deployment Diagram
@startuml
node "Drone Pipeline" {
  [Client Container] as Client
}
node "Detached Infrastructure" {
  [rsyslog Collector] as Server
}
Client -[#blue]> Server : UDP Port {log_port}
@enduml

## Component Diagram
@startuml
[System Events] -> [rsyslog-client]
[rsyslog-client] -> [Network]
[Network] -> [rsyslog-server]
[rsyslog-server] -> [Log File]
@enduml

## References
- ManageEngine Rsyslog Guide
- Better Stack Community: Centralized Logging
