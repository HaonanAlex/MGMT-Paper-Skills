from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_skill_frontmatter():
    text = read("SKILL.md")
    fm = text.split("---", 2)[1]
    assert re.search(r"^name:\s*mgmt-paper-project-management\s*$", fm, re.M)
    assert 'display_name: "MGMT - Paper - Project Management"' in fm
    assert "description:" in fm


def test_templates_exist():
    for rel in [
        "templates/project_board.md",
        "templates/risk_register.csv",
        "templates/weekly_plan.md",
        "references/milestones.md",
        "references/version-control.md",
    ]:
        assert (ROOT / rel).is_file()
        assert len(read(rel)) > 120


def test_management_terms_present():
    text = read("SKILL.md")
    for kw in ["项目地图", "里程碑", "风险登记", "周计划", "版本冻结"]:
        assert kw in text
