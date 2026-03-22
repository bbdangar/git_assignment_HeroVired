#!/usr/bin/env bash
set -euo pipefail
DATE="$(date +%F)"
BACKUP_FILE="/backups/nginx_backup_${DATE}.tar.gz"
VERIFY_LOG="/var/log/backup/backup_verification.log"

tar -czf "${BACKUP_FILE}" /etc/nginx /usr/share/nginx/html
echo "[$(date '+%F %T')] Nginx backup created: ${BACKUP_FILE}" >> "${VERIFY_LOG}"
tar -tzf "${BACKUP_FILE}" > /dev/null
echo "[$(date '+%F %T')] Nginx backup verification: OK (${BACKUP_FILE})" >> "${VERIFY_LOG}"