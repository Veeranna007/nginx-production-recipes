#!/bin/sh
# Self-signed certificate for local testing. Use Let's Encrypt on a real domain.
mkdir -p certs
openssl req -x509 -newkey rsa:2048 -nodes -days 30 -subj "/CN=localhost" \
  -keyout certs/server.key -out certs/server.crt
