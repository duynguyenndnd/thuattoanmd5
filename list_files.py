#!/usr/bin/env python3
"""
List all project files
"""
import os
from pathlib import Path

print("\n" + "="*80)
print("📂 PROJECT FILES - MD5 RESEARCH")
print("="*80 + "\n")

path = Path(".")

print("🔹 MAIN FILES (For Research):\n")

files_main = [
    ("md5_algorithm.py", "⭐ MD5 Algorithm Implementation (RFC 1321)"),
    ("md5_gui.py", "🖥️  GUI Interface for MD5 Research"),
]

for f, desc in files_main:
    if (path / f).exists():
        size = (path / f).stat().st_size
        print(f"  ✓ {f:<25} - {desc}")
        print(f"    └─ Size: {size:,} bytes\n")

print("\n📚 DOCUMENTATION:\n")

files_doc = [
    ("README.md", "Detailed documentation & algorithm explanation"),
    ("QUICK_START.md", "Quick start guide with examples"),
    ("SUMMARY.md", "Project summary & test results"),
]

for f, desc in files_doc:
    if (path / f).exists():
        size = (path / f).stat().st_size
        print(f"  ✓ {f:<25} - {desc}")

print("\n\n🧪 TEST FILES:\n")

test_files = [
    ("test_all_logic.py", "Comprehensive logic tests"),
    ("test_import_new.py", "Module import tests"),
    ("test_imports_new.py", "Module import tests (v2)"),
]

for f, desc in test_files:
    if (path / f).exists():
        print(f"  ✓ {f:<25} - {desc}")

print("\n\n⚙️  SUPPORT FILES:\n")

support_files = [
    ("config.py", "Configuration module"),
    ("utils.py", "Utility functions"),
    ("models.py", "Data models"),
    ("database.py", "SQLite database"),
    ("logger.py", "Logging system"),
    ("security.py", "Security utilities"),
    ("controllers.py", "Business logic controller"),
    ("main.py", "Main entry point (GUI)"),
]

for f, desc in support_files:
    if (path / f).exists():
        print(f"  ✓ {f:<25} - {desc}")

print("\n" + "="*80)
print("✅ PROJECT STRUCTURE COMPLETE")
print("="*80 + "\n")

print("🚀 QUICK START:\n")
print("  1. python md5_algorithm.py    → Test MD5 implementation")
print("  2. python md5_gui.py          → Open GUI interface")
print("  3. python QUICK_START.md      → View quick start guide")
print("\n📖 DOCUMENTATION:\n")
print("  → README.md for detailed explanation")
print("  → QUICK_START.md for examples")
print("  → md5_algorithm.py for source code")
print("\n" + "="*80)
