from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def test_skill_frontmatter():
    text = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
    assert text.startswith('---\n')
    assert 'name: mgmt-paper-qualitative' in text
    assert 'Gioia' in text


def test_templates_exist():
    for rel in ['templates/interview_protocol.md', 'templates/codebook.csv', 'templates/gioia_data_structure.md', 'templates/evidence_table.csv']:
        assert (ROOT / rel).is_file()


def test_references_cover_software_and_risks():
    workflow = (ROOT / 'references/qualitative-workflow.md').read_text(encoding='utf-8')
    software = (ROOT / 'references/software-workflow.md').read_text(encoding='utf-8')
    assert 'Reviewer Risks' in workflow
    assert 'NVivo' in software and 'MAXQDA' in software and 'ATLAS.ti' in software


def test_caqdas_cleaner_normalizes_export(tmp_path):
    raw = tmp_path / 'nvivo.csv'
    normalized = tmp_path / 'normalized.csv'
    evidence = tmp_path / 'evidence.csv'
    raw.write_text('Document,Speaker,Node,Quote,Comment\nint1,A,Trust,\"We trusted the platform\",memo\n', encoding='utf-8')

    proc = subprocess.run(
        [sys.executable, str(ROOT / 'scripts/clean_caqdas_export.py'), str(raw), str(normalized), '--evidence-output', str(evidence)],
        text=True,
        capture_output=True,
        check=False,
    )

    assert proc.returncode == 0
    assert 'normalized_rows=1' in proc.stdout
    assert 'source,participant,code,excerpt,memo' in normalized.read_text(encoding='utf-8')
    assert 'Trust' in evidence.read_text(encoding='utf-8')
