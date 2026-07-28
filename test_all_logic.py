#!/usr/bin/env python3
"""
test_all_logic.py - Kiểm tra toàn bộ logic của ứng dụng
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config import Config
from database import Database
from security import SecurityManager
from controllers import MD5Controller
from utils import calculate_md5, calculate_sha256, is_valid_file
from logger import Logger
import tempfile
import os

print("=" * 80)
print("🧪 TEST TOÀN BỘ LOGIC ỨNG DỤNG MD5 PRO".center(80))
print("=" * 80)

# Initialize
logger = Logger()
Config.init_directories()
db = Database(str(Config.DATABASE_PATH))
security = SecurityManager()
controller = MD5Controller(db, security)

print("\n✓ Khởi tạo thành công")

# ========== TEST 1: HASH TEXT ==========
print("\n" + "=" * 80)
print("TEST 1: HASH TEXT")
print("=" * 80)

test_text = "Hello, World! MD5 Pro"
print(f"Input: '{test_text}'")

try:
    md5, sha1, sha256 = controller.calculate_text_hash(test_text, add_to_history=True)
    print(f"✓ MD5:    {md5}")
    print(f"✓ SHA1:   {sha1}")
    print(f"✓ SHA256: {sha256}")
    assert len(md5) == 32, "MD5 phải có 32 ký tự hex"
    assert len(sha1) == 40, "SHA1 phải có 40 ký tự hex"
    assert len(sha256) == 64, "SHA256 phải có 64 ký tự hex"
    print("✓ Độ dài hash đúng")
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== TEST 2: HASH FILE ==========
print("\n" + "=" * 80)
print("TEST 2: HASH FILE")
print("=" * 80)

try:
    # Tạo file test
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("Test file content for MD5 hashing\n")
        test_file = f.name
    
    print(f"File test: {test_file}")
    
    md5, sha1, sha256 = controller.calculate_file_hash(test_file, add_to_history=True)
    print(f"✓ MD5:    {md5}")
    print(f"✓ SHA1:   {sha1}")
    print(f"✓ SHA256: {sha256}")
    
    # Verify file hash
    assert len(md5) == 32, "MD5 phải có 32 ký tự hex"
    print("✓ File hash được tính toán đúng")
    
    # Clean up
    os.unlink(test_file)
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== TEST 3: HASH VERIFICATION ==========
print("\n" + "=" * 80)
print("TEST 3: HASH VERIFICATION")
print("=" * 80)

try:
    test_input = "Verify test"
    correct_hash = calculate_md5(test_input, is_file=False)
    wrong_hash = "0" * 32
    
    print(f"Input: '{test_input}'")
    print(f"Correct hash: {correct_hash}")
    
    result1 = controller.verify_hash(test_input, correct_hash, is_file=False)
    print(f"✓ Verify đúng hash: {result1}")
    assert result1 == True, "Verify đúng hash phải trả về True"
    
    result2 = controller.verify_hash(test_input, wrong_hash, is_file=False)
    print(f"✓ Verify sai hash: {result2}")
    assert result2 == False, "Verify sai hash phải trả về False"
    
    print("✓ Verification logic đúng")
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== TEST 4: HISTORY ==========
print("\n" + "=" * 80)
print("TEST 4: HISTORY MANAGEMENT")
print("=" * 80)

try:
    # Get history
    history = controller.get_history(limit=10)
    print(f"✓ Lấy lịch sử: {len(history)} mục")
    
    # Search history
    search_result = controller.search_history("Hello")
    print(f"✓ Tìm kiếm lịch sử: {len(search_result)} kết quả")
    
    # Get statistics
    stats = controller.get_statistics()
    print(f"✓ Thống kê: {stats['total_records']} mục tổng cộng")
    print(f"  - Loại: {stats['type_counts']}")
    
    print("✓ History logic đúng")
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== TEST 5: SECURITY ==========
print("\n" + "=" * 80)
print("TEST 5: SECURITY FEATURES")
print("=" * 80)

try:
    # Password hashing
    password = "MySecurePassword123!"
    hashed, salt = security.hash_password(password)
    print(f"✓ Hash password: {hashed[:20]}...")
    
    # Verify password
    verified = security.verify_password(password, hashed, salt)
    print(f"✓ Verify password: {verified}")
    assert verified == True, "Password verify phải trả về True"
    
    # Wrong password
    wrong_verified = security.verify_password("WrongPassword", hashed, salt)
    print(f"✓ Verify sai password: {wrong_verified}")
    assert wrong_verified == False, "Verify sai password phải trả về False"
    
    # Password strength
    strength = security.get_password_strength(password)
    print(f"✓ Độ mạnh password: {strength}")
    
    # Text encryption
    encrypted = security.encrypt_text("test data")
    print(f"✓ Encrypt text: {encrypted[:20]}...")
    
    verified_enc = security.verify_encrypted_text(encrypted)
    print(f"✓ Verify encrypted: {verified_enc}")
    assert verified_enc == True, "Verify encrypted phải trả về True"
    
    print("✓ Security logic đúng")
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== TEST 6: SETTINGS ==========
print("\n" + "=" * 80)
print("TEST 6: SETTINGS MANAGEMENT")
print("=" * 80)

try:
    # Save setting
    controller.update_settings("theme", "dark")
    print("✓ Lưu cài đặt theme=dark")
    
    # Get setting
    theme = controller.get_setting("theme")
    print(f"✓ Lấy cài đặt: theme={theme}")
    assert theme == "dark", "Setting phải được lưu đúng"
    
    # Get with default
    missing = controller.get_setting("nonexistent", "default_value")
    print(f"✓ Lấy cài đặt không tồn tại: {missing}")
    assert missing == "default_value", "Default value phải được trả về"
    
    print("✓ Settings logic đúng")
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== TEST 7: DATABASE ==========
print("\n" + "=" * 80)
print("TEST 7: DATABASE OPERATIONS")
print("=" * 80)

try:
    from models import MD5History
    from datetime import datetime
    
    # Add history
    history_item = MD5History(
        input_text="test_data",
        input_type="text",
        md5_hash="098f6bcd4621d373cade4e832627b4f6",
        notes="Test note"
    )
    item_id = db.add_history(history_item)
    print(f"✓ Thêm history: ID={item_id}")
    
    # Get history
    all_history = db.get_history(limit=5)
    print(f"✓ Lấy 5 mục gần nhất: {len(all_history)} mục")
    
    # Search
    search = db.search_history("test")
    print(f"✓ Tìm kiếm 'test': {len(search)} kết quả")
    
    # Statistics
    stats = db.get_statistics()
    print(f"✓ Thống kê: {stats['total_records']} tổng mục")
    
    # Delete
    deleted = db.delete_history(item_id)
    print(f"✓ Xóa history: {deleted}")
    
    # Add comparison
    db.add_comparison("hash1", "hash2", True)
    print("✓ Thêm bản ghi so sánh")
    
    print("✓ Database logic đúng")
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== TEST 8: UTILS ==========
print("\n" + "=" * 80)
print("TEST 8: UTILITY FUNCTIONS")
print("=" * 80)

try:
    from utils import (
        calculate_md5, calculate_sha1, calculate_sha256,
        get_file_size, format_file_size, compare_hashes,
        extract_hash_from_text, truncate_text
    )
    
    # Hash calculations
    text = "test"
    md5 = calculate_md5(text)
    sha1 = calculate_sha1(text)
    sha256 = calculate_sha256(text)
    print(f"✓ Calculate hashes: MD5={md5[:8]}... SHA1={sha1[:8]}... SHA256={sha256[:8]}...")
    
    # File size
    size_str = format_file_size(1024*1024*2)  # 2MB
    print(f"✓ Format size: 2097152 bytes = {size_str}")
    assert "MB" in size_str or "2.00" in size_str, "Size format phải đúng"
    
    # Compare hashes
    match = compare_hashes("ABC", "abc")
    print(f"✓ Compare hashes (case insensitive): {match}")
    assert match == True, "Compare hashes không phân biệt chữ hoa/thường"
    
    # Extract hash
    extracted = extract_hash_from_text("  098f6bcd4621d373cade4e832627b4f6  ")
    print(f"✓ Extract MD5: {extracted}")
    assert extracted == "098f6bcd4621d373cade4e832627b4f6", "Extract hash phải đúng"
    
    # Truncate text
    truncated = truncate_text("This is a very long text that should be truncated", max_length=20)
    print(f"✓ Truncate text: {truncated}")
    assert len(truncated) <= 20, "Truncated text phải ngắn hơn max_length"
    
    print("✓ Utils logic đúng")
except Exception as e:
    print(f"✗ Lỗi: {e}")
    sys.exit(1)

# ========== SUMMARY ==========
print("\n" + "=" * 80)
print("✅ TẤT CẢ TEST ĐẠT! ỨNG DỤNG HOẠT ĐỘNG BÌNH THƯỜNG".center(80))
print("=" * 80)
print("\nCác tính năng đã kiểm tra:")
print("  ✓ Hash text (MD5, SHA1, SHA256)")
print("  ✓ Hash file")
print("  ✓ Verify hash")
print("  ✓ Lịch sử (thêm, xóa, tìm kiếm)")
print("  ✓ Security (password, encryption)")
print("  ✓ Settings (lưu, lấy)")
print("  ✓ Database (CRUD operations)")
print("  ✓ Utils (hàm tiện ích)")
print("\n" + "=" * 80)
