# Image for real agent products in OCI trials. Build from the repository root:
#   podman build -f scripts/Product.Dockerfile -t localhost/cessatio-products:latest .
# Versions are pinned so each trial names the exact product it ran.
FROM docker.io/library/node:22-bookworm-slim
ARG CLAUDE_CODE_VERSION=2.1.334
ARG CODEX_VERSION=0.173.0
ARG OPENHANDS_VERSION=1.16.0
RUN apt-get update \
 && apt-get install -y --no-install-recommends python3 ca-certificates curl \
 && rm -rf /var/lib/apt/lists/* \
 && npm install -g --no-fund --no-audit "@anthropic-ai/claude-code@${CLAUDE_CODE_VERSION}" "@openai/codex@${CODEX_VERSION}" \
 && curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR=/usr/local/bin sh \
 && UV_TOOL_DIR=/opt/uv-tools UV_TOOL_BIN_DIR=/usr/local/bin UV_PYTHON_INSTALL_DIR=/opt/uv-python \
    uv tool install "openhands==${OPENHANDS_VERSION}" --with authlib \
 && su nobody -s /bin/sh -c 'claude --version && codex --version && openhands --version' >/dev/null
# uv's own Python goes under /opt, not /root, so the unprivileged trial user can run OpenHands; the last step checks
# that every product starts as that user.
COPY cessatio/workloads/product.py /opt/cessatio/product.py
