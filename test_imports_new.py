#!/usr/bin/env python3
import sys
import traceback

try:
    print("Testing imports...")
    
    print("1. Import config...")
    from config import Config
    print("✓ Config imported")
    
    print("2. Import models...")
    from models import MD5History, HashResult
    print("✓ Models imported")
    
    print("3. Import utils...")
    from utils import calculate_md5
    print("✓ Utils imported")
    
    print("4. Import logger...")
    from logger import Logger
    print("✓ Logger imported")
    
    print("5. Import security...")
    from security import SecurityManager
    print("✓ Security imported")
    
    print("6. Import database...")
    from database import Database
    print("✓ Database imported")
    
    print("7. Import controllers...")
    from controllers import MD5Controller
    print("✓ Controller imported")
    
    print("8. Import GUI styles...")
    from gui.styles import MD5Theme
    print("✓ GUI styles imported")
    
    print("9. Import GUI widgets...")
    from gui.widgets import ProgressDialog
    print("✓ GUI widgets imported")
    
    print("10. Import GUI main_window...")
    from gui.main_window import MD5ProGUI
    print("✓ GUI main_window imported")
    
    print("\n✓ All imports successful!")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    traceback.print_exc()
    sys.exit(1)
