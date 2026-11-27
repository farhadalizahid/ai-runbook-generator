# Runbook: Disk space full

*Severity:* high
*Host:* example-server

---

## Summary
The root filesystem (/) is almost full. Services that write logs or temporary files may fail, and new deployments can break until space is freed.

## Symptoms
- Errors such as No space left on device
- Applications or databases failing to write data
- Log files not rotating or growing very large
- df -h shows / at 90% or higher

## Diagnosis Steps
- Check overall disk usage: df -h
- Check inode usage: df -i
- Find the biggest top-level folders: du -xh / --max-depth=1 | sort -rh | head
- Inspect log growth: du -sh /var/log/* | sort -rh | head
- List the largest files: find / -xdev -type f -size +500M -exec ls -lh {} \;
- Check Docker usage if installed: docker system df

## Resolution Steps
- Remove old compressed logs: find /var/log -name "*.gz" -mtime +7 -delete
- Clean the package cache: apt-get clean
- Trim the systemd journal: journalctl --vacuum-time=7d
- Remove unused Docker data: docker system prune -f
- Delete or archive large files found during diagnosis
- Confirm space is recovered: df -h

## Rollback
- Deleted logs and caches cannot be restored, so archive important files first with tar -czf backup.tar.gz <path>
- Restart any service that was stopped during cleanup: systemctl restart <service>

## Escalation
If usage stays above 90% after cleanup, escalate to the infrastructure team to expand the volume or move data to another disk.

---

This is an example runbook that shows the output format of the generator. Real runs produce content based on the live system data and the chosen scenario.
