"""runbook_generator.py
PURPOSE: The "brain" of the project.
 - Runbook: a data container for the final result
 - RunbookGenerator: builds the prompt, calls the local Ollama server,
   parses the JSON answer, and exports to Markdown / YAML.
"""
import json
import os
import urllib.request
from dataclasses import dataclass, field, asdict
from datetime import datetime
from string import Template

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2:1b")
TEMPLATE_FILE = "runbook_tempalte.md"  # name matches the file in your folder (typo kept)


@dataclass
class Runbook:
    title: str
    severity: str = "medium"
    hostname: str = ""
    summary: str = ""
    symptoms: list = field(default_factory=list)
    diagnosis: list = field(default_factory=list)
    resolution: list = field(default_factory=list)
    rollback: list = field(default_factory=list)
    escalation: str = ""
    generated: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))


class RunbookGenerator:
    def __init__(self, model=OLLAMA_MODEL, num_ctx=4096):
        self.model = model
        self.num_ctx = num_ctx  # context window (tokens) the model may use

    def _build_prompt(self, context, scenario):
        return (
            "You are a senior SRE. Write an incident runbook.\n"
            f"Incident scenario: {scenario}\n"
            f"System context (JSON): {json.dumps(context)}\n\n"
            "Reply ONLY with JSON using exactly these keys: "
            "severity, summary, symptoms (list), diagnosis (list of shell-command steps), "
            "resolution (list), rollback (list), escalation (string)."
        )

    def _call_ollama(self, prompt):
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "format": "json",  # forces valid JSON output
            "options": {"num_ctx": self.num_ctx, "temperature": 0.2},
        }
        req = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=1800) as resp:
            return json.loads(resp.read())["response"]

    def generate(self, context, scenario):
        raw = self._call_ollama(self._build_prompt(context, scenario))
        data = json.loads(raw)
        return Runbook(
            title=scenario,
            hostname=context.get("hostname", ""),
            severity=data.get("severity", "medium"),
            summary=data.get("summary", ""),
            symptoms=data.get("symptoms", []),
            diagnosis=data.get("diagnosis", []),
            resolution=data.get("resolution", []),
            rollback=data.get("rollback", []),
            escalation=data.get("escalation", ""),
        )

    @staticmethod
    def _bullets(items):
        return "\n".join(f"- {i}" for i in items)

    def to_markdown(self, rb, path):
        with open(TEMPLATE_FILE) as f:
            template = Template(f.read())
        text = template.safe_substitute(
            title=rb.title, severity=rb.severity, hostname=rb.hostname,
            generated=rb.generated, summary=rb.summary,
            symptoms=self._bullets(rb.symptoms),
            diagnosis=self._bullets(rb.diagnosis),
            resolution=self._bullets(rb.resolution),
            rollback=self._bullets(rb.rollback),
            escalation=rb.escalation,
        )
        with open(path, "w") as f:
            f.write(text)

    def to_yaml(self, rb, path):
        try:
            import yaml  # pip install pyyaml
            text = yaml.safe_dump(asdict(rb), sort_keys=False)
        except ImportError:
            text = json.dumps(asdict(rb), indent=2)  # JSON is valid YAML
        with open(path, "w") as f:
            f.write(text)
