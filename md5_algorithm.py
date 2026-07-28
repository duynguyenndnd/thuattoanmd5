#!/usr/bin/env python3
"""
md5_algorithm.py - Triển khai MD5 Algorithm từ đầu
Dành cho mục đích học tập và nghiên cứu

RFC 1321: The MD5 Message-Digest Algorithm
https://tools.ietf.org/html/rfc1321
"""

import struct
import io


class MD5:
    """
    Triển khai đầy đủ thuật toán MD5 theo RFC 1321
    
    MD5 là hàm hash cryptographic tạo ra một message digest 128-bit
    từ input có độ dài bất kỳ.
    """
    
    # MD5 Constants (Bảng hằng số)
    # Được tính từ sin(i) * 2^32 cho i từ 1 đến 64
    K = [
        0xd76aa478, 0xe8c7b756, 0x242070db, 0xc1bdceee,
        0xf57c0faf, 0x4787c62a, 0xa8304613, 0xfd469501,
        0x698098d8, 0x8b44f7af, 0xffff5bb1, 0x895cd7be,
        0x6b901122, 0xfd987193, 0xa679438e, 0x49b40821,
        0xf61e2562, 0xc040b340, 0x265e5a51, 0xe9b6c7aa,
        0xd62f105d, 0x02441453, 0xd8a1e681, 0xe7d3fbc8,
        0x21e1cde6, 0xc33707d6, 0xf4d50d87, 0x455a14ed,
        0xa9e3e905, 0xfcefa3f8, 0x676f02d9, 0x8d2a4c8a,
        0xfffa3942, 0x8771f681, 0x6d9d6122, 0xfde5380c,
        0xa4beea44, 0x4bdecfa9, 0xf6bb4b60, 0xbebfbc70,
        0x289b7ec6, 0xeaa127fa, 0xd4ef3085, 0x04881d05,
        0xd9d4d039, 0xe6db99e5, 0x1fa27cf8, 0xc4ac5665,
        0xf4292244, 0x432aff97, 0xab9423a7, 0xfc93a039,
        0x655b59c3, 0x8f0ccc92, 0xffeff47d, 0x85845dd1,
        0x6fa87e4f, 0xfe2ce6e0, 0xa3014314, 0x4e0811a1,
        0xf7537e82, 0xbd3af235, 0x2ad7d2bb, 0xeb86d391,
    ]
    
    # Shift amounts (Số lần shift cho mỗi vòng)
    S = [
        7, 12, 17, 22,  7, 12, 17, 22,  7, 12, 17, 22,  7, 12, 17, 22,
        5,  9, 14, 20,  5,  9, 14, 20,  5,  9, 14, 20,  5,  9, 14, 20,
        4, 11, 16, 23,  4, 11, 16, 23,  4, 11, 16, 23,  4, 11, 16, 23,
        6, 10, 15, 21,  6, 10, 15, 21,  6, 10, 15, 21,  6, 10, 15, 21,
    ]
    
    def __init__(self):
        """Khởi tạo MD5 hash object"""
        # Các giá trị khởi tạo (Magic numbers)
        self.a0 = 0x67452301
        self.b0 = 0xefcdab89
        self.c0 = 0x98badcfe
        self.d0 = 0x10325476
        
        self.message = b''
    
    def update(self, data: bytes):
        """Cập nhật hash với dữ liệu mới"""
        if isinstance(data, str):
            data = data.encode('utf-8')
        self.message += data
    
    def digest(self) -> bytes:
        """Trả về message digest dưới dạng bytes"""
        return self._md5()
    
    def hexdigest(self) -> str:
        """Trả về message digest dưới dạng hex string"""
        return self.digest().hex()
    
    def _md5(self) -> bytes:
        """
        Thuật toán MD5 chính
        
        Bước 1: Đệm message (Padding)
        Bước 2: Chia nhỏ thành 512-bit blocks
        Bước 3: Xử lý từng block
        """
        # Bước 1: Đệm message
        message = self.message
        original_bit_length = len(message) * 8
        
        # Thêm bit '1' (0x80 = 10000000 binary)
        message += b'\x80'
        
        # Thêm các bit '0' để length ≡ 448 (mod 512)
        while (len(message) % 64) != 56:
            message += b'\x00'
        
        # Thêm original length (64-bit, little-endian)
        message += struct.pack('<Q', original_bit_length)
        
        # Bước 2 & 3: Xử lý từng 512-bit block
        a, b, c, d = self.a0, self.b0, self.c0, self.d0
        
        for chunk_start in range(0, len(message), 64):
            chunk = message[chunk_start:chunk_start + 64]
            
            # Chia chunk thành 16 words (32-bit mỗi cái)
            X = list(struct.unpack('<16I', chunk))
            
            # Lưu lại giá trị ban đầu
            aa, bb, cc, dd = a, b, c, d
            
            # 64 phép toán (4 vòng, mỗi vòng 16 phép)
            for i in range(64):
                # Lựa chọn hàm F dựa trên vòng
                if i < 16:
                    f = (b & c) | ((~b) & d)
                    g = i
                elif i < 32:
                    f = (d & b) | ((~d) & c)
                    g = (5 * i + 1) % 16
                elif i < 48:
                    f = b ^ c ^ d
                    g = (3 * i + 5) % 16
                else:
                    f = c ^ (b | (~d))
                    g = (7 * i) % 16
                
                # Phép toán chính
                temp = d
                d = c
                c = b
                b = (b + self._left_rotate((a + f + self.K[i] + X[g]) & 0xffffffff, self.S[i])) & 0xffffffff
                a = temp
            
            # Cộng kết quả vào giá trị hash
            a = (a + aa) & 0xffffffff
            b = (b + bb) & 0xffffffff
            c = (c + cc) & 0xffffffff
            d = (d + dd) & 0xffffffff
        
        # Trả về kết quả (little-endian)
        return struct.pack('<4I', a, b, c, d)
    
    @staticmethod
    def _left_rotate(value: int, shift: int) -> int:
        """
        Xoay trái (Left Rotate) một số 32-bit
        
        Ví dụ: left_rotate(0x12345678, 8) = 0x34567812
        """
        return ((value << shift) | (value >> (32 - shift))) & 0xffffffff


def md5(data: bytes | str) -> str:
    """
    Tính MD5 hash của dữ liệu
    
    Args:
        data: Dữ liệu cần hash (bytes hoặc string)
        
    Returns:
        Hex string của MD5 hash (32 ký tự)
    """
    h = MD5()
    h.update(data)
    return h.hexdigest()


# Test - So sánh với hashlib
if __name__ == '__main__':
    import hashlib
    
    test_cases = [
        b'',
        b'a',
        b'abc',
        b'message digest',
        b'abcdefghijklmnopqrstuvwxyz',
        b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789',
        b'The quick brown fox jumps over the lazy dog',
        'Việt Nam'.encode('utf-8'),
    ]
    
    print("=" * 80)
    print("MD5 Algorithm Implementation Test")
    print("=" * 80)
    
    for data in test_cases:
        our_hash = md5(data)
        std_hash = hashlib.md5(data).hexdigest()
        
        match = "✓" if our_hash == std_hash else "✗"
        display_data = data.decode('utf-8') if len(data) < 30 else data.decode('utf-8', errors='ignore')[:27] + "..."
        
        print(f"\n{match} Input: '{display_data}'")
        print(f"  Our MD5:  {our_hash}")
        print(f"  Expected: {std_hash}")
        print(f"  Match: {our_hash == std_hash}")
