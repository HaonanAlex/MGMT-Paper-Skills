#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MCP_MODULES = {
    "mgmt-paper-local-analysis-mcp": {
        "env": {
            "LOCAL_ANALYSIS_ALLOW_ROOTS": str(ROOT),
            "LOCAL_ANALYSIS_AUDIT_LOG": str(ROOT / "build" / "local-analysis-audit.jsonl"),
        }
    },
    "mgmt-paper-nsfc-mcp": {"env": {}},
    "mgmt-paper-cn-academic-search-mcp": {
        "env": {
            "WANFANG_TOKEN": "",
            "CQVIP_TOKEN": "",
            "CNKI_TOKEN": "",
        }
    },
    "mgmt-paper-cn-finance-data-mcp": {
        "env": {
            "TUSHARE_TOKEN": "",
        }
    },
    "mgmt-paper-research-visuals-mcp": {
        "env": {
            "OPENAI_API_KEY": "",
            "REPLICATE_API_TOKEN": "",
        }
    },
}

PYTHON_MODULES = {
    "mgmt-paper-local-analysis-mcp": "local_analysis_mcp",
    "mgmt-paper-nsfc-mcp": "nsfc_mcp",
    "mgmt-paper-cn-academic-search-mcp": "cn_academic_search_mcp",
    "mgmt-paper-cn-finance-data-mcp": "wind_cn_mcp",
    "mgmt-paper-research-visuals-mcp": "econ_image_mcp",
}


def command_for(module: str) -> list[str]:
    module_root = ROOT / module
    script = module_root / ".venv" / "bin" / module
    if script.exists():
        return [str(script)]
    return ["python3", "-m", PYTHON_MODULES[module]]


def main() -> int:
    servers = {}
    for module, meta in MCP_MODULES.items():
        if not (ROOT / module).exists():
            continue
        command = command_for(module)
        servers[module] = {
            "command": command[0],
            "args": command[1:],
            "env": meta["env"],
        }
    print(json.dumps({"mcpServers": servers}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
