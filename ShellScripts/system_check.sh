#!/bin/bash
echo "=========================================="
echo "   AUTOMATED SYSTEM HEALTH & BACKUP       "
echo "=========================================="
echo "Date & Time : $(date)"
echo "Logged User : $(whoami)"
echo ""
echo "--- Memory Status ---"
free -h | grep Mem
echo ""
echo "--- Disk Usage ---"
df -h / | tail -n 1
echo ""
echo "--- Creating Backup of Linux Folder ---"
mkdir -p ~/DeveloperPortfolio/ShellScripts/backups
tar -czf ~/DeveloperPortfolio/ShellScripts/backups/linux_backup_$(date +%F).tar.gz -C ~/DeveloperPortfolio Linux
echo "Backup saved successfully!"
