# Variables

The following variables allow for variation in the exercise setup.

- `{RSYSLOG_PORT}`: The port used for remote logging.
    - Possible values: `514`, `1514`, `10514`.
- `{RSYSLOG_PROTO}`: The protocol used for transmission.
    - Possible values: `udp`, `tcp`.
- `{SERVER_HOST}`: The hostname of the centralized log server.
    - Possible values: `detached-server`, `log-aggregator`.
