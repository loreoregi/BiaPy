"""
The biapy skill (``skill/SKILL.md``): the steps and rules for AI agents that use BiaPy. ``biapy mcp --setup`` copies
it where the agent looks for skills, the MCP server offers it to agents that don't load skills (resource
``biapy://skill/SKILL.md`` and prompt 'skill'), and ``biapy skill`` prints it. It must import without the MCP SDK.
"""
import shutil
from pathlib import Path

import yaml

SKILL_NAME = "biapy"
SKILL_DIR = Path(__file__).parent / "skill"
SKILL_FILE = SKILL_DIR / "SKILL.md"


def _front_matter_and_body():
    """The front matter (YAML between '---' lines) of SKILL.md as a dict, and the rest of the file."""
    text = SKILL_FILE.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    _, front, body = text.split("---", 2)
    return yaml.safe_load(front) or {}, body.lstrip("\n")


def skill_text() -> str:
    """The skill without its front matter: what an agent reads."""
    return _front_matter_and_body()[1]


def skill_description() -> str:
    """The 'description' of the skill: when to use it."""
    return _front_matter_and_body()[0].get("description", "")


def copy_skill(skills_dir) -> Path:
    """
    Copy the skill to ``skills_dir`` (e.g. ``~/.claude/skills``), as ``<skills_dir>/biapy``, replacing an older copy.

    Returns
    -------
    Path
        The folder of the copy.
    """
    dest = Path(skills_dir) / SKILL_NAME
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(SKILL_DIR, dest, ignore=shutil.ignore_patterns("__pycache__"))
    return dest
