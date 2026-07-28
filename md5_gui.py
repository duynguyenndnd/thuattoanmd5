#!/usr/bin/env python3
"""
md5_gui.py - GUI đơn giản cho MD5 Research
Tập trung hoàn toàn vào MD5 Algorithm
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import hashlib
from md5_algorithm import MD5
import os


class MD5ResearchGUI:
    """GUI cho nghiên cứu MD5"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("MD5 Research Tool")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)
        
        # Setup style
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
    
    def setup_ui(self):
        """Thiết lập giao diện"""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Header
        header = ttk.Label(main_frame, text="MD5 Research Tool - Thuật Toán MD5", 
                          font=('Arial', 14, 'bold'))
        header.pack(anchor=tk.W, pady=(0, 15))
        
        # Notebook
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill='both', expand=True)
        
        # Tab 1: Text Hash
        self.text_tab = ttk.Frame(notebook)
        notebook.add(self.text_tab, text='Hash Text')
        self.setup_text_tab()
        
        # Tab 2: File Hash
        self.file_tab = ttk.Frame(notebook)
        notebook.add(self.file_tab, text='Hash File')
        self.setup_file_tab()
        
        # Tab 3: Analysis
        self.analysis_tab = ttk.Frame(notebook)
        notebook.add(self.analysis_tab, text='Analysis')
        self.setup_analysis_tab()
    
    def setup_text_tab(self):
        """Tab hash text"""
        content = ttk.Frame(self.text_tab)
        content.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Input
        ttk.Label(content, text="Input Text:", font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        self.text_input = scrolledtext.ScrolledText(content, height=6, font=('Courier', 10))
        self.text_input.pack(fill='both', expand=True, pady=(5, 15))
        
        # Buttons
        btn_frame = ttk.Frame(content)
        btn_frame.pack(fill='x', pady=(0, 15))
        ttk.Button(btn_frame, text="Hash (Custom MD5)", command=self.hash_custom).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="Hash (Standard MD5)", command=self.hash_standard).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="Clear", command=lambda: self.text_input.delete('1.0', tk.END)).pack(side=tk.LEFT)
        
        # Results
        ttk.Label(content, text="Results:", font=('Arial', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        
        result_frame = ttk.LabelFrame(content, text="", borderwidth=1)
        result_frame.pack(fill='x')
        
        # Custom MD5
        row1 = ttk.Frame(result_frame)
        row1.pack(fill='x', padx=10, pady=10)
        ttk.Label(row1, text="Custom MD5:", width=15, font=('Arial', 9, 'bold')).pack(side=tk.LEFT)
        self.custom_md5 = tk.Entry(row1, font=('Courier', 9), state='readonly')
        self.custom_md5.pack(side=tk.LEFT, fill='x', expand=True, padx=10)
        ttk.Button(row1, text="Copy", command=lambda: self._copy(self.custom_md5)).pack(side=tk.LEFT)
        
        # Standard MD5
        row2 = ttk.Frame(result_frame)
        row2.pack(fill='x', padx=10, pady=10)
        ttk.Label(row2, text="Standard MD5:", width=15, font=('Arial', 9, 'bold')).pack(side=tk.LEFT)
        self.standard_md5 = tk.Entry(row2, font=('Courier', 9), state='readonly')
        self.standard_md5.pack(side=tk.LEFT, fill='x', expand=True, padx=10)
        ttk.Button(row2, text="Copy", command=lambda: self._copy(self.standard_md5)).pack(side=tk.LEFT)
        
        # Match
        row3 = ttk.Frame(result_frame)
        row3.pack(fill='x', padx=10, pady=10)
        ttk.Label(row3, text="Match:", width=15, font=('Arial', 9, 'bold')).pack(side=tk.LEFT)
        self.match_label = ttk.Label(row3, text="", font=('Arial', 11, 'bold'), foreground='green')
        self.match_label.pack(side=tk.LEFT, padx=10)
    
    def setup_file_tab(self):
        """Tab hash file"""
        content = ttk.Frame(self.file_tab)
        content.pack(fill='both', expand=True, padx=20, pady=20)
        
        # File selection
        btn_frame = ttk.Frame(content)
        btn_frame.pack(fill='x', pady=(0, 15))
        ttk.Button(btn_frame, text="Select File", command=self.select_file).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="Clear", command=self.clear_file).pack(side=tk.LEFT)
        
        # File info
        self.file_label = ttk.Label(content, text="No file selected", foreground='#666')
        self.file_label.pack(anchor=tk.W, pady=(0, 15))
        
        # Progress
        self.file_progress = ttk.Progressbar(content, mode='indeterminate')
        self.file_progress.pack(fill='x', pady=(0, 15))
        
        # Results
        ttk.Label(content, text="Results:", font=('Arial', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        
        result_frame = ttk.LabelFrame(content, text="", borderwidth=1)
        result_frame.pack(fill='x')
        
        # Custom MD5
        row1 = ttk.Frame(result_frame)
        row1.pack(fill='x', padx=10, pady=10)
        ttk.Label(row1, text="Custom MD5:", width=15, font=('Arial', 9, 'bold')).pack(side=tk.LEFT)
        self.file_custom_md5 = tk.Entry(row1, font=('Courier', 9), state='readonly')
        self.file_custom_md5.pack(side=tk.LEFT, fill='x', expand=True, padx=10)
        ttk.Button(row1, text="Copy", command=lambda: self._copy(self.file_custom_md5)).pack(side=tk.LEFT)
        
        # Standard MD5
        row2 = ttk.Frame(result_frame)
        row2.pack(fill='x', padx=10, pady=10)
        ttk.Label(row2, text="Standard MD5:", width=15, font=('Arial', 9, 'bold')).pack(side=tk.LEFT)
        self.file_standard_md5 = tk.Entry(row2, font=('Courier', 9), state='readonly')
        self.file_standard_md5.pack(side=tk.LEFT, fill='x', expand=True, padx=10)
        ttk.Button(row2, text="Copy", command=lambda: self._copy(self.file_standard_md5)).pack(side=tk.LEFT)
        
        # Match
        row3 = ttk.Frame(result_frame)
        row3.pack(fill='x', padx=10, pady=10)
        ttk.Label(row3, text="Match:", width=15, font=('Arial', 9, 'bold')).pack(side=tk.LEFT)
        self.file_match_label = ttk.Label(row3, text="", font=('Arial', 11, 'bold'), foreground='green')
        self.file_match_label.pack(side=tk.LEFT, padx=10)
    
    def setup_analysis_tab(self):
        """Tab phân tích"""
        content = ttk.Frame(self.analysis_tab)
        content.pack(fill='both', expand=True, padx=20, pady=20)
        
        ttk.Label(content, text="MD5 Algorithm Information", font=('Arial', 12, 'bold')).pack(anchor=tk.W)
        
        info_text = scrolledtext.ScrolledText(content, height=25, font=('Courier', 9), state='normal')
        info_text.pack(fill='both', expand=True, pady=10)
        
        info = """MD5 (Message-Digest Algorithm 5) - RFC 1321

📋 THÔNG TIN CƠ BẢN:
• Hash function: Tạo signature 128-bit từ input bất kỳ
• Output length: 128 bits (32 hex characters)
• Input length: Không giới hạn
• One-way function: Không thể reverse hash để lấy input
• Deterministic: Cùng input luôn tạo cùng output

🔧 CẤU TRÚC THUẬT TOÁN:
1. Padding: Đệm message để length ≡ 448 (mod 512)
2. Append length: Thêm độ dài gốc (64-bit little-endian)
3. Initialize: 4 giá trị 32-bit (A, B, C, D)
   - A = 0x67452301
   - B = 0xefcdab89
   - C = 0x98badcfe
   - D = 0x10325476

4. Process blocks: Xử lý từng 512-bit block
   - 4 vòng (round), mỗi vòng 16 phép
   - Total: 64 phép toán
   - Dùng bảng hằng số từ sin(i)

5. Output: Nối A, B, C, D theo thứ tự little-endian

📊 ĐẶC ĐIỂM:
✓ Nhanh: Phù hợp cho checksum và digital signatures
✓ Deterministic: Đầu vào giống → Đầu ra giống
✗ Weak: Bị tìm thấy hash collision năm 2004
✗ Not suitable: Cho cryptographic signatures mới

⚠️  CẢNH BÁO BẢO MẬT:
MD5 không nên dùng cho:
• Cryptographic digital signatures
• Password hashing (dùng bcrypt, scrypt, argon2)
• Dữ liệu nhạy cảm

✅ HỢP LỆ DÙNG CHO:
• File integrity verification
• Cache keys
• Database checksums
• Legacy systems

📚 THAM KHẢO:
RFC 1321: https://tools.ietf.org/html/rfc1321
"""
        
        info_text.insert('1.0', info)
        info_text.config(state='disabled')
    
    def hash_custom(self):
        """Hash với custom MD5 implementation"""
        text = self.text_input.get('1.0', tk.END).strip()
        if not text:
            messagebox.showwarning("Error", "Please enter text!")
            return
        
        try:
            md5_obj = MD5()
            md5_obj.update(text)
            hash_value = md5_obj.hexdigest()
            
            self.custom_md5.config(state='normal')
            self.custom_md5.delete(0, tk.END)
            self.custom_md5.insert(0, hash_value)
            self.custom_md5.config(state='readonly')
            
            self.check_match()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def hash_standard(self):
        """Hash với standard hashlib MD5"""
        text = self.text_input.get('1.0', tk.END).strip()
        if not text:
            messagebox.showwarning("Error", "Please enter text!")
            return
        
        try:
            hash_value = hashlib.md5(text.encode('utf-8')).hexdigest()
            
            self.standard_md5.config(state='normal')
            self.standard_md5.delete(0, tk.END)
            self.standard_md5.insert(0, hash_value)
            self.standard_md5.config(state='readonly')
            
            self.check_match()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def check_match(self):
        """Kiểm tra match"""
        try:
            custom = self.custom_md5.get() if self.custom_md5.get() else ""
            standard = self.standard_md5.get() if self.standard_md5.get() else ""
            
            if custom and standard:
                if custom == standard:
                    self.match_label.config(text="✓ MATCH", foreground='green')
                else:
                    self.match_label.config(text="✗ NO MATCH", foreground='red')
        except:
            pass
    
    def select_file(self):
        """Chọn file"""
        file_path = filedialog.askopenfilename()
        if file_path:
            self.file_label.config(text=f"File: {file_path}")
            self.hash_file_both(file_path)
    
    def clear_file(self):
        """Xóa file info"""
        self.file_label.config(text="No file selected")
        self.file_custom_md5.config(state='normal')
        self.file_custom_md5.delete(0, tk.END)
        self.file_custom_md5.config(state='readonly')
        self.file_standard_md5.config(state='normal')
        self.file_standard_md5.delete(0, tk.END)
        self.file_standard_md5.config(state='readonly')
        self.file_match_label.config(text="")
    
    def hash_file_both(self, file_path):
        """Hash file với cả custom và standard"""
        try:
            self.file_progress.start()
            self.root.update()
            
            # Custom MD5
            with open(file_path, 'rb') as f:
                md5_obj = MD5()
                while chunk := f.read(8192):
                    md5_obj.update(chunk)
                custom_hash = md5_obj.hexdigest()
            
            # Standard MD5
            with open(file_path, 'rb') as f:
                standard_hash = hashlib.md5(f.read()).hexdigest()
            
            # Display
            self.file_custom_md5.config(state='normal')
            self.file_custom_md5.delete(0, tk.END)
            self.file_custom_md5.insert(0, custom_hash)
            self.file_custom_md5.config(state='readonly')
            
            self.file_standard_md5.config(state='normal')
            self.file_standard_md5.delete(0, tk.END)
            self.file_standard_md5.insert(0, standard_hash)
            self.file_standard_md5.config(state='readonly')
            
            # Check match
            if custom_hash == standard_hash:
                self.file_match_label.config(text="✓ MATCH", foreground='green')
            else:
                self.file_match_label.config(text="✗ NO MATCH", foreground='red')
            
            messagebox.showinfo("Success", "File hashed successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            self.file_progress.stop()
    
    def _copy(self, entry):
        """Copy entry value"""
        try:
            value = entry.get()
            if value:
                self.root.clipboard_clear()
                self.root.clipboard_append(value)
                messagebox.showinfo("Success", "Copied to clipboard!")
        except:
            pass


def main():
    root = tk.Tk()
    app = MD5ResearchGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
