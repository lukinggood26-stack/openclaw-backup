#!/bin/bash
# OpenClaw Workspace Backup Script
# Backs up entire workspace to GitHub every 2 hours

set -e

WORKSPACE_DIR="/home/papa/.openclaw/workspace"
REPO_URL="git@github.com:lukinggood26/openclaw-backup.git"
BRANCH="master"
TIMESTAMP=$(date +"%Y-%m-%d %H:%M:%S")

cd "$WORKSPACE_DIR"

# Add all workspace files
git add -A

# Check if there are changes to commit
if git diff --cached --quiet; then
    echo "[$TIMESTAMP] No changes to commit"
    exit 0
fi

# Commit with timestamp
git commit -m "Backup: $TIMESTAMP

- Workspace auto-backup
- Skills, memory, config included
- Cron-triggered backup"

# Push to remote (if configured)
if git remote get-url origin &>/dev/null; then
    git push origin "$BRANCH"
    echo "[$TIMESTAMP] Backup pushed to GitHub"
else
    echo "[$TIMESTAMP] Committed locally (no remote configured)"
fi

echo "[$TIMESTAMP] Backup completed successfully"