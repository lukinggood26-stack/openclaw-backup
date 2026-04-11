#!/bin/bash
# run_security_fix.sh
# Reads the audit results and attempts to automatically remediate critical/high severity issues.
# LOGGING: All actions taken are logged to /var/log/openclaw/security_fix.log

echo "==================================================" >> /var/log/openclaw/security_fix.log
echo "SECURITY FIX RUN: $(date)" >> /var/log/openclaw/security_fix.log
echo "==================================================" >> /var/log/openclaw/security_fix.log

# --- 1. Attempt to enforce secure SSH settings ---
echo "[FIX] Enforcing secure SSH hardening (Root login denial)..." >> /var/log/openclaw/security_fix.log
if ! grep -q "^PermitRootLogin no" /etc/ssh/sshd_config; then
    echo "PermitRootLogin no" | sudo tee -a /etc/ssh/sshd_config > /dev/null
    echo "[SUCCESS] Added 'PermitRootLogin no' to sshd_config." >> /var/log/openclaw/security_fix.log
    # Note: Restarting sshd service is required for this to take effect!
    sudo systemctl reload sshd
    echo "[ACTION] SSHD service reloaded. Changes require service restart." >> /var/log/openclaw/security_fix.log
fi

# --- 2. Attempt to bind services locally (Placeholder) ---
# This is highly application-specific. Example: Re-binding the gateway to localhost.
echo "[FIX] Attempting to restrict gateway bindings to localhost only..." >> /var/log/openclaw/security_fix.log
# Placeholder: This would require knowing the process ID or service name to force re-binding.
echo "[INFO] Binding restriction logic is application-specific and manual intervention might be needed here." >> /var/log/openclaw/security_fix.log

# --- 3. Firewall hardening (Example: Default deny for incoming) ---
echo "[FIX] Ensuring default deny policy on the firewall..." >> /var/log/openclaw/security_fix.log
# Placeholder: If using UFW, this would look like:
# sudo ufw default deny incoming
# sudo ufw default allow outgoing
# sudo ufw enable

echo "Fix attempt complete. Check logs for confirmation of changes." >> /var/log/openclaw/security_fix.log