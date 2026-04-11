#!/bin/bash
# run_security_audit.sh
# Runs a comprehensive security audit on the local machine and OpenClaw gateway bindings.
# LOGGING: Outputs all findings to /var/log/openclaw/security_audit.log

echo "==================================================" >> /var/log/openclaw/security_audit.log
echo "SECURITY AUDIT RUN: $(date)" >> /var/log/openclaw/security_audit.log
echo "==================================================" >> /var/log/openclaw/security_audit.log

# --- 1. Open Ports Check (Requires net-tools or equivalent) ---
echo "[CHECK] Running port scan for open services..." >> /var/log/openclaw/security_audit.log
# Placeholder: Replace with actual port scanning tool call (e.g., nmap)
if command -v nmap &> /dev/null; then
    nmap -sT -p- localhost >> /var/log/openclaw/security_audit.log 2>&1
else
    echo "[WARN] nmap not found. Skipping detailed port scan." >> /var/log/openclaw/security_audit.log
fi

# --- 2. Gateway Authentication Check ---
echo "[CHECK] Verifying OpenClaw gateway authentication..." >> /var/log/openclaw/security_audit.log
# Placeholder: Assume an 'openclaw' command exists for status check
if ! openclaw gateway status; then
    echo "[CRITICAL] OpenClaw Gateway status check failed. Authentication may be lost." >> /var/log/openclaw/security_audit.log
else
    echo "[INFO] Gateway status check passed." >> /var/log/openclaw/security_audit.log
fi

# --- 3. Localhost Binding Check ---
echo "[CHECK] Verifying local binding restrictions..." >> /var/log/openclaw/security_audit.log
# Placeholder: Check running processes/network listeners that shouldn't be exposed.
if netstat -ltn | grep -E '0.0.0.0|::' | grep -v "127.0.0.1"; then
    echo "[WARNING] Network listeners found bound to 0.0.0.0 or ::. Review process list for unexpected public-facing services." >> /var/log/openclaw/security_audit.log
else
    echo "[INFO] Local services appear appropriately bound (or no non-localhost services found)." >> /var/log/openclaw/security_audit.log
fi

# --- 4. SSH Configuration Check ---
echo "[CHECK] Reviewing SSH configuration..." >> /var/log/openclaw/security_audit.log
# Placeholder: Check for weak SSH settings or required key presence.
if ! grep -q "^PermitRootLogin no" /etc/ssh/sshd_config; then
    echo "[HIGH] Root login is not explicitly denied in sshd_config." >> /var/log/openclaw/security_audit.log
fi

# --- 5. Firewall Rule Verification ---
echo "[CHECK] Verifying firewall rules (iptables/ufw)..." >> /var/log/openclaw/security_audit.log
# Placeholder: This command depends heavily on the host OS firewall.
if command -v ufw &> /dev/null; then
    ufw status verbose >> /var/log/openclaw/security_audit.log 2>&1
else
    echo "[WARN] UFW command not found. Skipping detailed firewall status check." >> /var/log/openclaw/security_audit.log
fi

echo "Audit complete. Findings logged to /var/log/openclaw/security_audit.log" >> /var/log/openclaw/security_audit.log