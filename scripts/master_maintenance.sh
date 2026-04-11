#!/bin/bash
# Script directory structure check
# This script acts as a master orchestration script for system maintenance.
# It calls the dedicated audit scripts in the correct sequence.

# Source the necessary common functions or configuration files if needed.

echo "Starting full system maintenance cycle..."
echo "=================================================="

# Step 1: Run Security Audit (Non-destructive reading)
echo "-> Running Security Audit (Open Ports, Gateway Status, etc.)..."
/home/papa/.openclaw/scripts/run_security_audit.sh

# Wait a moment between major system checks for clean logs
sleep 1

# Step 2: Run API Key Audit (Checking billing/usage)
echo "-> Running API Key Audit (Usage and Spend Check)..."
/home/papa/.openclaw/scripts/run_api_key_audit.sh

# Wait a moment
sleep 1

# Step 3: Run Cleanup/Fix Script (Only runs if audit flags HIGH/CRITICAL issues)
# For a simple cron job, we let the audit script determine if the fix script should run,
# or we can make the fix script check the audit log for triggers.
echo "-> Running Security Fix/Remediation Pass (Will attempt fixes based on log analysis)..."
/home/papa/.openclaw/scripts/run_security_fix.sh

echo "=================================================="
echo "SYSTEM MAINTENANCE CYCLE COMPLETE."
echo "Check /var/log/openclaw/ for detailed reports."
echo "=================================================="