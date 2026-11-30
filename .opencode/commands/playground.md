---
description: Start the Sloperator playground in the background on an optional port
---

Requested port: $ARGUMENTS

TCP listeners:
!`lsof -nP -iTCP -sTCP:LISTEN`

1. Use `8080` if the requested port is blank. Otherwise, require a single decimal integer from 1 to 65535.
2. Check the listeners before starting the server. Inspect candidate PIDs' full command lines to identify an existing Sloperator `playground/server.py` process. If one is already listening, report its URL and stop. If another process occupies the requested port, report the conflict and stop.
3. From the project root, start `uv run playground/server.py <port>` as a background shell task, substituting the validated port. Verify that the playground is serving before reporting `http://localhost:<port>`.
