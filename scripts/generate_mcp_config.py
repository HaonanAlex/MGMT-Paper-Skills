#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MCP_MODULES = {
    "local-analysis-mcp": {
        "env": {
            "LOCAL_ANALYSIS_ALLOW_ROOTS": str(ROOT),
            "LOCAL_ANALYSIS_AUDIT_LOG": str(ROOT / "build" / "local-analysis-audit.jsonl"),
        }
    },
    "nsfc-mcp": {"env": {}},
    "cn-academic-search-mcp": {
        "env": {
            "WANFANG_TOKEN": "",
            "CQVIP_TOKEN": "",
            "CNKI_TOKEN": "",
        }
    },
    "wind-cn-mcp": {
        "env": {
            "TUSHARE_TOKEN": "",
        }
    },
    "econ-image-mcp": {
        "env": {
            "OPENAI_API_KEY": "",
            "REPLICATE_API_TOKEN": "",
        }
    },
}


def command_for(module: str) -> list[str]:
    module_root = ROOT / module
    script = module_root / ".venv" / "bin" / module
    if script.exists():
        return [str(script)]
    return ["python3", "-m", module.replace("-", "_")]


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

