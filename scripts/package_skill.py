#!/usr/bin/env python3
"""Package the kimi-cli-i18n skill into a .skill file."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from zipfile import ZipFile


def package_skill() -> Path:
    """Package the skill into a .skill file."""
    skill_dir = Path(__file__).parent.parent
    skill_name = skill_dir.name
    output_file = skill_dir.parent / f"{skill_name}.skill"
    
    # Create temp directory for clean packaging
    temp_dir = skill_dir.parent / f".{skill_name}_temp"
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
    
    # Copy skill files to temp directory
    shutil.copytree(skill_dir, temp_dir / skill_name)
    
    # Create zip file
    with ZipFile(output_file, "w") as zf:
        for file_path in (temp_dir / skill_name).rglob("*"):
            if file_path.is_file():
                arcname = file_path.relative_to(temp_dir)
                zf.write(file_path, arcname)
    
    # Clean up temp directory
    shutil.rmtree(temp_dir)
    
    return output_file


def main() -> int:
    """Main entry point."""
    print("Packaging kimi-cli-i18n skill...")
    
    output_file = package_skill()
    
    print(f"[OK] Skill packaged: {output_file}")
    print()
    print("To install this skill on another computer:")
    print("1. Copy the .skill file to the target computer")
    print("2. Extract it to ~/.kimi/skills/ (or ~/.config/agents/skills/)")
    print("3. Run: python ~/.kimi/skills/kimi-cli-i18n/scripts/apply_i18n_patch.py")
    print()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
