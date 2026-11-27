"""generate_runbook.py
PURPOSE: The entry point. Runs the 5-step workflow from the lab.
Run:  python3 generate_runbook.py
"""
import os
import sys

from collect_context import SystemContextCollector
from runbook_generator import RunbookGenerator

SCENARIOS = [
    "High CPU usage",
    "Disk space full",
    "Service down (nginx not responding)",
    "Out of memory (OOM killer active)",
]


def main():
    """Main workflow for runbook generation."""
    # 1. Collect system context
    print("[1/5] Collecting system context...")
    context = SystemContextCollector().collect()

    # 2. Define incident scenario
    print("[2/5] Choose an incident scenario:")
    for i, s in enumerate(SCENARIOS, 1):
        print(f"  {i}. {s}")
    choice = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Number: "))
    scenario = SCENARIOS[choice - 1]

    # 3. Generate runbook using AI
    print(f"[3/5] Generating runbook for '{scenario}' (can take a while on CPU)...")
    generator = RunbookGenerator()
    runbook = generator.generate(context, scenario)

    # 4. Export to markdown and YAML
    print("[4/5] Exporting...")
    os.makedirs("output", exist_ok=True)
    base = scenario.lower().replace(" ", "_").replace("(", "").replace(")", "")
    md_path, yaml_path = f"output/{base}.md", f"output/{base}.yaml"
    generator.to_markdown(runbook, md_path)
    generator.to_yaml(runbook, yaml_path)

    # 5. Display summary
    print("[5/5] Done.")
    print(f"  Title:    {runbook.title}")
    print(f"  Severity: {runbook.severity}")
    print(f"  Steps:    {len(runbook.diagnosis)} diagnosis, {len(runbook.resolution)} resolution")
    print(f"  Files:    {md_path}, {yaml_path}")


if __name__ == "__main__":
    main()
