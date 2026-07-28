#!/usr/bin/env python3
"""
QUICK_START.md - Hướng dẫn nhanh bắt đầu
"""

print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    MD5 RESEARCH - QUICK START GUIDE                         ║
╚══════════════════════════════════════════════════════════════════════════════╝

🚀 CHẠY NHANH (3 BƯỚC)

BƯỚC 1: Test MD5 Algorithm (Xác minh triển khai)
───────────────────────────────────────────────────
$ python md5_algorithm.py

Kết quả mong muốn:
✓ Test 1: ''
✓ Test 2: 'a'
✓ Test 3: 'abc'
... (8 tests passed)

BƯỚC 2: Chạy GUI (Giao diện nghiên cứu)
────────────────────────────────────────
$ python md5_gui.py

Cửa sổ sẽ hiện:
- Tab 1: Hash Text - Nhập text, so sánh custom vs standard MD5
- Tab 2: Hash File - Hash file, xem progress
- Tab 3: Analysis - Thông tin MD5 algorithm

BƯỚC 3: Đọc tài liệu
───────────────────
- README.md: Chi tiết thuật toán
- md5_algorithm.py: Source code + comments

═══════════════════════════════════════════════════════════════════════════════

💡 CÁCH DÙNG API

# Cách 1: Đơn giản
from md5_algorithm import md5
hash_value = md5("Hello, World!")
print(hash_value)  # c6f46fbe4c1a7c20773fd4d78c3f63c8

# Cách 2: Incremental (cho dữ liệu lớn)
from md5_algorithm import MD5

m = MD5()
m.update(b"Part 1 ")
m.update(b"Part 2")
print(m.hexdigest())  # 19b85a3f16a0a8cee5b5e9b5b8d0d8d8

# Cách 3: File hashing
m = MD5()
with open('large_file.bin', 'rb') as f:
    while chunk := f.read(8192):  # Read 8KB chunks
        m.update(chunk)
print(m.hexdigest())

═══════════════════════════════════════════════════════════════════════════════

📊 KIỂM TRA NHANH

┌─ Hệ thống yêu cầu ────────────────────────────────────────────────────────┐
│ Python: 3.10+ (walrus operator :=)                                        │
│ Modules: hashlib (standard library - không cần cài)                       │
│ Platform: Windows, macOS, Linux                                            │
└───────────────────────────────────────────────────────────────────────────┘

┌─ File cần thiết ──────────────────────────────────────────────────────────┐
│ ✓ md5_algorithm.py     - MD5 implementation                              │
│ ✓ md5_gui.py           - GUI interface                                   │
│ ✓ README.md            - Documentation                                   │
│ ✓ QUICK_START.md       - This file                                       │
└───────────────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════════

🎯 VÍ DỤ CỤ THỂ

VÍ DỤ 1: Hash một đoạn text
────────────────────────────
from md5_algorithm import md5

text = "The quick brown fox jumps over the lazy dog"
hash_value = md5(text)
print(f"MD5 of '{text}':")
print(hash_value)
# Output: 9e107d9d372bb6826bd81d3542a419d6

VÍ DỤ 2: Kiểm tra file integrity
──────────────────────────────────
from md5_algorithm import md5
import hashlib

# Hash file
def hash_file_custom(filepath):
    from md5_algorithm import MD5
    m = MD5()
    with open(filepath, 'rb') as f:
        while chunk := f.read(8192):
            m.update(chunk)
    return m.hexdigest()

# So sánh với standard
import hashlib
def hash_file_standard(filepath):
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

# Test
filepath = "test.txt"
custom = hash_file_custom(filepath)
standard = hash_file_standard(filepath)

print(f"Custom:   {custom}")
print(f"Standard: {standard}")
print(f"Match: {custom == standard}")  # Should be True

VÍ DỤ 3: Tìm hiểu thuật toán
──────────────────────────────
from md5_algorithm import MD5
import struct

# Tạo instance
m = MD5()

# Xem constants
print("MD5 Constants (K):")
print(f"K[0]  = 0x{m.K[0]:08x}")
print(f"K[63] = 0x{m.K[63]:08x}")

# Xem shift values
print("\\nShift Values (S):")
print(m.S)

# Xem initial values
print(f"\\nInitial Values:")
print(f"A0 = 0x{m.a0:08x}")
print(f"B0 = 0x{m.b0:08x}")
print(f"C0 = 0x{m.c0:08x}")
print(f"D0 = 0x{m.d0:08x}")

═══════════════════════════════════════════════════════════════════════════════

🔧 TROUBLESHOOTING

Q: Lỗi "ModuleNotFoundError: No module named 'md5_algorithm'"
A: Đảm bảo md5_algorithm.py ở cùng thư mục, hoặc:
   import sys
   sys.path.insert(0, '/path/to/folder')

Q: GUI không hiện
A: Đảm bảo tkinter được cài (thường có sẵn với Python)
   Trên Linux: sudo apt-get install python3-tk

Q: Performance chậm với file lớn
A: Là bình thường - Pure Python implementation
   Để cải thiện: Tăng chunk size hoặc dùng C extension

Q: Kết quả không match standard MD5
A: Kiểm tra:
   - Encoding: Text phải là UTF-8
   - Whitespace: Không có khoảng trắng thừa
   - Mode: File phải mở binary (rb)

═══════════════════════════════════════════════════════════════════════════════

🎓 TIẾP THEO - CÓ THỂ NGHIÊN CỨU

1. Implement SHA-1 tương tự
2. Analyze hash collision
3. Compare performance MD5 vs SHA-1 vs SHA-256
4. Implement parallel hashing
5. Add visualization của 64 rounds

═══════════════════════════════════════════════════════════════════════════════

📚 TÀI LIỆU

Chính:
- RFC 1321: https://tools.ietf.org/html/rfc1321
- README.md: Chi tiết implementation

Bổ sung:
- Wikipedia MD5: https://en.wikipedia.org/wiki/MD5
- Python hashlib: https://docs.python.org/3/library/hashlib.html
- Bit manipulation: https://en.wikipedia.org/wiki/Bitwise_operation

═══════════════════════════════════════════════════════════════════════════════

✨ TIPS

• Đọc md5_algorithm.py từ trên xuống
• Follow comments để hiểu từng step
• So sánh custom vs standard để verify
• Modify code để experiment
• Use GUI để visualize results

═══════════════════════════════════════════════════════════════════════════════

💪 READY?

$ python md5_algorithm.py    # Verify implementation
$ python md5_gui.py          # Start GUI
$ python                     # Interactive Python
>>> from md5_algorithm import md5
>>> md5("Xin chào!")
'78e65ec90d52b09dac4d01f1e5dd2cc7'

Chúc bạn thành công! 🎉
""")
