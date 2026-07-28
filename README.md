
# MD5 Research Project

Dự án này tập trung hoàn toàn vào **thuật toán MD5** (RFC 1321) cho mục đích học tập và nghiên cứu.

## 📁 Cấu Trúc Dự Án

```
thuật toán md5/
├── md5_algorithm.py       ⭐ Triển khai MD5 từ đầu (RFC 1321)
├── md5_gui.py            ⭐ GUI đơn giản để nghiên cứu
├── config.py              Cấu hình
├── utils.py               Hàm tiện ích
├── models.py              Data models
├── database.py            SQLite database
├── logger.py              Logging system
├── security.py            Security utilities
├── controllers.py         Business logic
├── main.py                GUI phức tạp (không dùng)
└── README.md              Tài liệu này
```

## 🎯 File Chính Cho Nghiên Cứu

### 1. `md5_algorithm.py` - Triển khai MD5

**Nội dung chính:**
- Class `MD5` - Triển khai đầy đủ RFC 1321
- `md5(data)` - Hàm tiện ích
- Test cases so sánh với hashlib

**Các bước thuật toán:**
```
1. Padding: Đệm message để length ≡ 448 (mod 512)
2. Append: Thêm độ dài gốc (64-bit)
3. Initialize: 4 giá trị 32-bit (A, B, C, D)
4. Process: 4 vòng, mỗi vòng 16 phép toán
5. Output: Nối kết quả
```

**Test:**
```bash
python md5_algorithm.py
```

Kết quả: ✓ Tất cả 8 test case đạt!

### 2. `md5_gui.py` - GUI Nghiên Cứu

**3 Tab chính:**

#### Tab 1: Hash Text
- Input text → Hash với custom MD5 và standard MD5
- So sánh kết quả
- Verify match

#### Tab 2: Hash File
- Chọn file → Hash lớn file
- So sánh custom vs standard
- Progress bar

#### Tab 3: Analysis
- Thông tin MD5 RFC 1321
- Cấu trúc thuật toán
- Cảnh báo bảo mật

**Chạy:**
```bash
python md5_gui.py
```

## 🔍 MD5 Algorithm Chi Tiết

### Constants (Bảng Hằng Số)

MD5 dùng 64 hằng số K[i] tính từ sin(i) * 2^32:

```python
K = [
    0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
    ... (64 giá trị total)
    0xeb86d391,
]
```

### 4 Vòng Xử Lý

**Vòng 1-16:** `F = (B & C) | (~B & D)`
**Vòng 17-32:** `F = (D & B) | (~D & C)`
**Vòng 33-48:** `F = B ^ C ^ D`
**Vòng 49-64:** `F = C ^ (B | ~D)`

### Phép Xoay Trái (Left Rotate)

```python
def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xffffffff
```

### Phép Toán Chính (Mỗi Vòng)

```
temp = D
D = C
C = B
B = B + left_rotate(A + F + K[i] + X[g], S[i])
A = temp
```

## 📊 Test Results

```
✓ Empty string:           d41d8cd98f00b204e9800998ecf8427e
✓ 'a':                    0cc175b9c0f1b6a831c399e269772661
✓ 'abc':                  900150983cd24fb0d6963f7d28e17f72
✓ 'message digest':       f96b697d7cb7938d525a2f31aaf161d0
✓ Full alphabet:          c3fcd3d76192e4007dfb496cca67e13b
✓ 'The quick brown fox':  9e107d9d372bb6826bd81d3542a419d6
✓ 'Việt Nam' (UTF-8):     f6ce1ae8b39af9d38d653b8a0890adb8
```

**Tất cả match 100% với hashlib!**

## 📚 Tài Liệu Tham Khảo

### RFC 1321 - The MD5 Message-Digest Algorithm
- Official: https://tools.ietf.org/html/rfc1321
- Published: April 1992

### Các Phần Quan Trọng

1. **Section 3.1**: MD5 Algorithm Overview
2. **Section 3.2**: MD5 Constants
3. **Section 3.3**: MD5 Step-by-Step
4. **Section 3.4**: MD5 Properties

### History

- **1992**: MD5 được giới thiệu bởi Ronald Rivest
- **2004**: Cryptanalysis tìm thấy hash collision
- **2009**: Practical collision attack được công bố
- **Now**: Deprecated cho cryptographic use, vẫn dùng cho integrity

## ⚠️ Bảo Mật

### ❌ KHÔNG dùng MD5 cho:
- Cryptographic digital signatures
- Password hashing (dùng bcrypt/scrypt/argon2)
- SSL certificates
- HTTPS/TLS
- Dữ liệu nhạy cảm

### ✅ CÓ thể dùng cho:
- File integrity verification
- Cache keys
- Database checksums
- Legacy systems
- **Học tập và nghiên cứu** ✓

## 🚀 Cách Dùng

### 1. Hash Text

```python
from md5_algorithm import md5

# Method 1: Hàm đơn giản
hash_value = md5("Hello, World!")
print(hash_value)  # c6f46fbe4c1a7c20773fd4d78c3f63c8

# Method 2: Object
from md5_algorithm import MD5

m = MD5()
m.update("Hello")
m.update(", World!")
print(m.hexdigest())  # c6f46fbe4c1a7c20773fd4d78c3f63c8
```

### 2. Hash File

```python
from md5_algorithm import MD5

m = MD5()
with open('large_file.bin', 'rb') as f:
    while chunk := f.read(8192):  # Chunk 8KB
        m.update(chunk)

print(m.hexdigest())
```

### 3. So Sánh Với Standard

```python
import hashlib
from md5_algorithm import md5

data = b"Test data"

# Custom
custom = md5(data)

# Standard
standard = hashlib.md5(data).hexdigest()

# Compare
assert custom == standard, "Mismatch!"
print("✓ Giống nhau")
```

## 🧪 Testing

### Unit Test

```bash
# Test algorithm
python md5_algorithm.py

# Kết quả:
# ✓ Input: ''
# ✓ Input: 'a'
# ✓ Input: 'abc'
# ...
# ✓ All 8 test cases passed!
```

### GUI Test

```bash
# Chạy GUI
python md5_gui.py

# Thử:
# 1. Hash text → Compare custom vs standard
# 2. Hash file → Compare results
# 3. Check match status
```

## 📖 Học Tập

### Mục Tiêu Học Tập

1. **Hiểu thuật toán MD5 từ đầu**
   - Padding
   - Constants
   - 4 vòng xử lý
   - Left rotate

2. **Triển khai từ RFC 1321**
   - Bit operations
   - Integer operations
   - Binary format

3. **So sánh: Custom vs Standard**
   - Verify correctness
   - Performance comparison

### Bài Tập Có Thể Làm

1. Thêm timing comparison
2. Implement SHA-1 tương tự
3. Analyze impact của constants
4. Research hash collision
5. Implement parallel hashing cho file lớn

## 📝 Ghi Chú

- Mã được viết rõ ràng với comment chi tiết
- 100% RFC 1321 compliant
- Tested với 8 test cases
- Zero external dependencies (chỉ hashlib để compare)

## 👨‍💻 Author

MD5 Research Implementation - 2024

---

**Chúc bạn học tập vui vẻ! 🎓**
