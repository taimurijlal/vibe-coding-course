# Sandbox image for the Vibe Coding Masterclass 2027 labs.
# Build:  docker build -t vibe-labs setup/
# Run:    bash setup/run-sandbox.sh
FROM node:22-bookworm

RUN apt-get update && apt-get install -y --no-install-recommends \
        python3 python3-pip python3-venv git curl ca-certificates jq \
    && rm -rf /var/lib/apt/lists/*

# Scanners used in the labs
RUN pip3 install --break-system-packages semgrep mcp anthropic requests
ARG GITLEAKS_VERSION=8.24.3
RUN curl -sSL "https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}/gitleaks_${GITLEAKS_VERSION}_linux_x64.tar.gz" \
      | tar -xz -C /usr/local/bin gitleaks

# Coding agent CLI (swap for your agent of choice)
RUN npm install -g @anthropic-ai/claude-code promptfoo

# Run as an unprivileged user
RUN useradd -m student
USER student
WORKDIR /home/student/labs
