#!/usr/bin/env python3
"""
Quick deployment script for kimi-cli-i18n.
This script can be run standalone to apply the i18n patch.
"""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> int:
    """Run the apply_i18n_patch script."""
    script_dir = Path(__file__).parent
    apply_script = script_dir / "apply_i18n_patch.py"
    
    if not apply_script.exists():
        print("Error: apply_i18n_patch.py not found")
        return 1
    
    # Read and execute the apply script
    script_content = apply_script.read_text(encoding="utf-8")
    exec(script_content)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
