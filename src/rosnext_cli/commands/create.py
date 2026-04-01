from pathlib import Path
import re


VALID_PROJECT_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9_-]*$")


def prompt(text: str, default: str | None = None) -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{text}{suffix}: ").strip()
    if not value and default is not None:
        return default
    return value


def confirm(text: str, default: bool = True) -> bool:
    suffix = "[Y/n]" if default else "[y/N]"
    value = input(f"{text} {suffix}: ").strip().lower()

    if not value:
        return default

    return value in ("y", "yes")


def write_file(path: Path, content: str, executable: bool = False):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

    if executable:
        path.chmod(0o755)


def validate_project_name(project_name: str):
    if not VALID_PROJECT_RE.match(project_name):
        raise ValueError(
            "Invalid project name. Use letters, numbers, underscores or hyphens, "
            "and start with a letter."
        )


def project_readme(project_name: str, ros_distro: str) -> str:
    return f"""# {project_name}

This project was generated with RosNext.

## Requirements

- Ubuntu 22.04 or compatible
- ROS 2 {ros_distro.capitalize()}
- `colcon`
- `rosdep`

## Quick start

```bash
cd ~/{project_name}
./scripts/bootstrap.sh
source scripts/dev.sh
./scripts/run.sh