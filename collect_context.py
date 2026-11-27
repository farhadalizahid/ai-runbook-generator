"""collect_context.py
PURPOSE: Gather facts about the machine (the "context") that the AI will use
to write a runbook that fits THIS system, not a generic one.
"""
import os
import platform
import shutil
import socket
import subprocess


class SystemContextCollector:
    def _run(self, cmd):
        """Run a shell command safely; return its output or '' on failure."""
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
            return result.stdout.strip()
        except Exception:
            return ""

    def _memory(self):
        """Read RAM info from /proc/meminfo (Linux only)."""
        info = {}
        try:
            with open("/proc/meminfo") as f:
                for line in f:
                    key, value = line.split(":")
                    info[key] = int(value.split()[0]) // 1024  # kB -> MB
        except OSError:
            return {}
        return {
            "total_mb": info.get("MemTotal"),
            "available_mb": info.get("MemAvailable"),
        }

    def collect(self):
        total, used, free = shutil.disk_usage("/")
        return {
            "hostname": socket.gethostname(),
            "os": platform.platform(),
            "kernel": platform.release(),
            "cpu_count": os.cpu_count(),
            "load_avg": os.getloadavg(),
            "memory": self._memory(),
            "disk_root": {
                "total_gb": round(total / 1e9, 1),
                "used_gb": round(used / 1e9, 1),
                "free_gb": round(free / 1e9, 1),
            },
            "failed_services": self._run(
                ["systemctl", "--failed", "--no-legend", "--plain"]
            ),
            "top_processes": self._run(
                ["ps", "-eo", "pid,comm,%cpu,%mem", "--sort=-%cpu"]
            ).splitlines()[:6],
        }


if __name__ == "__main__":
    import json
    print(json.dumps(SystemContextCollector().collect(), indent=2))
