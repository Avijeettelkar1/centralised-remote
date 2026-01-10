# Exercise: Centralized Remote Logging

This exercise demonstrates how to setup a centralized logging infrastructure using `rsyslog` and a detached server in a CI/CD pipeline.

## Scenario
You have a distributed application where multiple nodes need to send their logs to a central server for auditing and debugging.

## Variables Used
- **Port**: 514
- **Protocol**: udp
- **Server Host**: detached-server

## Goal
Configure the current node (Client) to forward all logs (`*.*`) to the `{SERVER_HOST}` on port `{RSYSLOG_PORT}` using `{RSYSLOG_PROTO}`.
