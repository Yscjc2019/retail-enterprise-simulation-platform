FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# Workaround for the outdated Yarn APT repository signature.
# Yarn is not required by this project; Node.js is provided separately.
USER root

RUN rm -f /etc/apt/sources.list.d/yarn.list \
    && apt-get update

USER vscode
