# Sandbox image for the Vibe Coding Masterclass 2027 labs.
# Build:  docker build -t vibe-labs setup/
# Run:    bash setup/run-sandbox.sh
FROM node:22-bookworm

RUN apt-get update && apt-get install -y --no-install-recommends \
        python3 python3-pip python3-venv pipx git curl ca-certificates jq \
    && rm -rf /var/lib/apt/lists/*

# Lab Python packages live in their own venv, which is first on PATH, so `python3` and `pip`
# inside the sandbox use it (no PEP 668 "externally-managed-environment" errors).
# Lab 07 needs the MCP Python SDK v2 (mcp.server.mcpserver).
ENV VIRTUAL_ENV=/opt/labs-venv PATH=/opt/labs-venv/bin:$PATH
RUN python3 -m venv /opt/labs-venv \
    && pip install --no-cache-dir "mcp>=2" anthropic requests \
    && python -c "import mcp.server.mcpserver"

# Semgrep pins mcp<2, so it gets its own isolated environment via pipx.
ENV PIPX_HOME=/opt/pipx PIPX_BIN_DIR=/usr/local/bin
RUN pipx install semgrep

# gitleaks: pick the binary that matches the image architecture (x64 or arm64).
ARG GITLEAKS_VERSION=8.24.3
ARG TARGETARCH
RUN case "${TARGETARCH:-amd64}" in arm64) GL_ARCH=arm64 ;; *) GL_ARCH=x64 ;; esac \
    && curl -sSL "https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}/gitleaks_${GITLEAKS_VERSION}_linux_${GL_ARCH}.tar.gz" \
      | tar -xz -C /usr/local/bin gitleaks \
    && gitleaks version

# Coding agent CLI (swap for your agent of choice)
RUN npm install -g @anthropic-ai/claude-code promptfoo

# Run as an unprivileged user who can still pip install into the labs venv
RUN useradd -m student && chown -R student /opt/labs-venv
USER student
WORKDIR /home/student/labs
