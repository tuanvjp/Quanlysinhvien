import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc

# ==========================================
# HAM KET NOI CSDL
# ==========================================
def get_db_connection():
    try:
        conn_str = (
            r'DRIVER={SQL Server};'
            r'SERVER=localhost;' # Doi thanh ten Server cua ban neu can
            r'DATABASE=QuanLySinhVien;'
            r'Trusted_Connection=yes;'
        )
        return pyodbc.connect(conn_str)
    except Exception as e:
        messagebox.showerror("Loi", f"Khong the ket noi CSDL: {e}")
        return None

# ==========================================
# MAN HINH CHINH (DASHBOARD)
# ==========================================
class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("He Thong Quan Ly Sinh Vien - Nhom 14")
        self.root.geometry("1100x600")
        
        # Tao he thong Tab (Notebook)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(pady=10, expand=True, fill='both')
        
        # ================= TAB 1: SINH VIEN =================
        self.tab_sinhvien = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_sinhvien, text=' Quan Ly Sinh Vien ')
        self.setup_sinhvien_tab()
        
        # ================= TAB 2: GIANG VIEN =================
        self.tab_giangvien = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_giangvien, text=' Quan Ly Giang Vien ')
        self.setup_giangvien_tab()

        # ================= TAB 3: LOP HOC PHAN =================
        self.tab_lophocphan = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_lophocphan, text=' Lop Hoc Phan & Diem ')
        self.setup_lophocphan_tab()
        
    # ---------------------------------------------------------
    # SETUP & LOAD DU LIEU: SINH VIEN
    # ---------------------------------------------------------
    def setup_sinhvien_tab(self):
        frame_data = tk.Frame(self.tab_sinhvien)
        frame_data.pack(fill='both', expand=True, padx=20, pady=20)
        
        columns = ("MaSV", "HoTen", "NgaySinh", "GioiTinh", "NganhHoc")
        self.tree_sv = ttk.Treeview(frame_data, columns=columns, show="headings", height=15)
        self.tree_sv.heading("MaSV", text="Ma SV")
        self.tree_sv.heading("HoTen", text="Ho va Ten")
        self.tree_sv.heading("NgaySinh", text="Ngay Sinh")
        self.tree_sv.heading("GioiTinh", text="Gioi Tinh")
        self.tree_sv.heading("NganhHoc", text="Nganh Hoc")
        
        self.tree_sv.column("MaSV", width=100, anchor=tk.CENTER)
        self.tree_sv.column("NgaySinh", width=120, anchor=tk.CENTER)
        self.tree_sv.column("GioiTinh", width=100, anchor=tk.CENTER)
        
        self.tree_sv.pack(fill='both', expand=True)
        
        btn_load = tk.Button(self.tab_sinhvien, text="Tai Du Lieu Sinh Vien", command=self.load_sinhvien_data, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        btn_load.pack(pady=10)
        self.load_sinhvien_data()
        
    def load_sinhvien_data(self):
        for row in self.tree_sv.get_children():
            self.tree_sv.delete(row)
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT MaSV, HoTen, CONVERT(VARCHAR, NgaySinh, 103), GioiTinh, NganhHoc FROM SinhVien")
            for row in cursor.fetchall():
                self.tree_sv.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4]))
            conn.close()

    # ---------------------------------------------------------
    # SETUP & LOAD DU LIEU: GIANG VIEN
    # ---------------------------------------------------------
    def setup_giangvien_tab(self):
        frame_data = tk.Frame(self.tab_giangvien)
        frame_data.pack(fill='both', expand=True, padx=20, pady=20)
        
        columns = ("MaGV", "HoTen", "ChuyenNganh", "Email", "SoDienThoai", "BoMon")
        self.tree_gv = ttk.Treeview(frame_data, columns=columns, show="headings", height=15)
        self.tree_gv.heading("MaGV", text="Ma GV")
        self.tree_gv.heading("HoTen", text="Ho va Ten")
        self.tree_gv.heading("ChuyenNganh", text="Chuyen Nganh")
        self.tree_gv.heading("Email", text="Email")
        self.tree_gv.heading("SoDienThoai", text="So Dien Thoai")
        self.tree_gv.heading("BoMon", text="Bo Mon")
        
        self.tree_gv.column("MaGV", width=100, anchor=tk.CENTER)
        self.tree_gv.column("SoDienThoai", width=120, anchor=tk.CENTER)
        
        self.tree_gv.pack(fill='both', expand=True)
        
        btn_load = tk.Button(self.tab_giangvien, text="Tai Du Lieu Giang Vien", command=self.load_giangvien_data, bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
        btn_load.pack(pady=10)
        self.load_giangvien_data()

    def load_giangvien_data(self):
        for row in self.tree_gv.get_children():
            self.tree_gv.delete(row)
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT MaGV, HoTen, ChuyenNganh, Email, SoDienThoai, BoMon FROM GiangVien")
            for row in cursor.fetchall():
                self.tree_gv.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4], row[5]))
            conn.close()

    # ---------------------------------------------------------
    # SETUP & LOAD DU LIEU: LOP HOC PHAN (Ket hop JOIN)
    # ---------------------------------------------------------
    def setup_lophocphan_tab(self):
        frame_data = tk.Frame(self.tab_lophocphan)
        frame_data.pack(fill='both', expand=True, padx=20, pady=20)
        
        columns = ("MaLHP", "TenKhoaHoc", "TenGiangVien", "ThoiGianHoc", "DiaDiemHoc")
        self.tree_lhp = ttk.Treeview(frame_data, columns=columns, show="headings", height=15)
        self.tree_lhp.heading("MaLHP", text="Ma LHP")
        self.tree_lhp.heading("TenKhoaHoc", text="Mon Hoc")
        self.tree_lhp.heading("TenGiangVien", text="Giang Vien Phu Trach")
        self.tree_lhp.heading("ThoiGianHoc", text="Thoi Gian")
        self.tree_lhp.heading("DiaDiemHoc", text="Dia Diem")
        
        self.tree_lhp.column("MaLHP", width=100, anchor=tk.CENTER)
        
        self.tree_lhp.pack(fill='both', expand=True)
        
        btn_load = tk.Button(self.tab_lophocphan, text="Tai Danh Sach Lop", command=self.load_lophocphan_data, bg="#FF9800", fg="white", font=("Arial", 10, "bold"))
        btn_load.pack(pady=10)
        self.load_lophocphan_data()

    def load_lophocphan_data(self):
        for row in self.tree_lhp.get_children():
            self.tree_lhp.delete(row)
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            # Dung lenh JOIN de lay ten Mon Hoc va ten Giang Vien thay vi chi hien thi Ma
            query = """
                SELECT L.MaLHP, K.TenKhoaHoc, G.HoTen, L.ThoiGianHoc, L.DiaDiemHoc
                FROM LopHocPhan L
                JOIN KhoaHoc K ON L.MaKH = K.MaKH
                JOIN GiangVien G ON L.MaGV = G.MaGV
            """
            cursor.execute(query)
            for row in cursor.fetchall():
                self.tree_lhp.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4]))
            conn.close()

# ==========================================
# MAN HINH DANG NHAP (LOGIN)
# ==========================================
class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Dang Nhap He Thong")
        self.root.geometry("400x250")
        self.root.eval('tk::PlaceWindow . center') 
        
        tk.Label(root, text="DANG NHAP", font=("Arial", 16, "bold"), fg="blue").pack(pady=15)
        
        frame_form = tk.Frame(root)
        frame_form.pack(pady=10)
        
        tk.Label(frame_form, text="Tai Khoan:").grid(row=0, column=0, padx=10, pady=5)
        self.txt_username = tk.Entry(frame_form, width=25)
        self.txt_username.grid(row=0, column=1)
        ##self.txt_username.insert(0, "admin") # Dien san de test cho nhanh
        
        tk.Label(frame_form, text="Mat Khau:").grid(row=1, column=0, padx=10, pady=5)
        self.txt_password = tk.Entry(frame_form, width=25, show="*") 
        self.txt_password.grid(row=1, column=1)
        ##self.txt_password.insert(0, "123456") # Dien san de test cho nhanh
        
        btn_login = tk.Button(root, text="Dang Nhap", command=self.check_login, bg="blue", fg="white", width=15)
        btn_login.pack(pady=10)
        
    def check_login(self):
        user = self.txt_username.get()
        pwd = self.txt_password.get()
        
        if not user or not pwd:
            messagebox.showwarning("Canh bao", "Vui long nhap day du thong tin!")
            return
            
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT VaiTro FROM TaiKhoan WHERE TenDangNhap=? AND MatKhau=?", (user, pwd))
            result = cursor.fetchone()
            conn.close()
            
            if result:
                # messagebox.showinfo("Thanh Cong", f"Chao mung {result[0]}!")
                self.root.destroy() 
                
                main_root = tk.Tk()
                app = MainWindow(main_root)
                main_root.mainloop()
            else:
                messagebox.showerror("Loi", "Sai tai khoan hoac mat khau!")
# ==========================================
# MAN HINH CHINH (DASHBOARD)
# ==========================================
class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("He Thong Quan Ly Sinh Vien - Nhom 14")
        self.root.geometry("1100x600")
        
        # Tao he thong Tab (Notebook)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(pady=10, expand=True, fill='both')
        
        # ================= TAB 1: SINH VIEN =================
        self.tab_sinhvien = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_sinhvien, text=' Quan Ly Sinh Vien ')
        self.setup_sinhvien_tab()
        
        # ================= TAB 2: GIANG VIEN =================
        self.tab_giangvien = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_giangvien, text=' Quan Ly Giang Vien ')
        self.setup_giangvien_tab()

        # ================= TAB 3: LOP HOC PHAN =================
        self.tab_lophocphan = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_lophocphan, text=' Lop Hoc Phan & Diem ')
        self.setup_lophocphan_tab()
        
    # ---------------------------------------------------------
    # SETUP & LOAD DU LIEU: SINH VIEN
    # ---------------------------------------------------------
    def setup_sinhvien_tab(self):
        # --- THEM KHUNG TIM KIEM O TREN CUNG ---
        frame_search = tk.Frame(self.tab_sinhvien)
        frame_search.pack(fill='x', padx=20, pady=10)
        
        tk.Label(frame_search, text="Tim kiem (Ma SV / Ho Ten):", font=("Arial", 10, "bold")).pack(side='left', padx=5)
        self.txt_search_sv = tk.Entry(frame_search, width=40, font=("Arial", 10))
        self.txt_search_sv.pack(side='left', padx=5)
        
        btn_search = tk.Button(frame_search, text="Tim Kiem", command=self.search_sinhvien_data, bg="#FFC107", font=("Arial", 9, "bold"))
        btn_search.pack(side='left', padx=5)
        
        btn_reset = tk.Button(frame_search, text="Hien Tat Ca", command=self.load_sinhvien_data, bg="#9E9E9E", fg="white", font=("Arial", 9, "bold"))
        btn_reset.pack(side='left', padx=5)
        
        # --- KHUNG HIEN THI DU LIEU (LUOI) ---
        frame_data = tk.Frame(self.tab_sinhvien)
        frame_data.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ("MaSV", "HoTen", "NgaySinh", "GioiTinh", "NganhHoc")
        self.tree_sv = ttk.Treeview(frame_data, columns=columns, show="headings", height=15)
        self.tree_sv.heading("MaSV", text="Ma SV")
        self.tree_sv.heading("HoTen", text="Ho va Ten")
        self.tree_sv.heading("NgaySinh", text="Ngay Sinh")
        self.tree_sv.heading("GioiTinh", text="Gioi Tinh")
        self.tree_sv.heading("NganhHoc", text="Nganh Hoc")
        
        self.tree_sv.column("MaSV", width=100, anchor=tk.CENTER)
        self.tree_sv.column("NgaySinh", width=120, anchor=tk.CENTER)
        self.tree_sv.column("GioiTinh", width=100, anchor=tk.CENTER)
        
        self.tree_sv.pack(fill='both', expand=True)
        
        self.load_sinhvien_data()
        
    # Ham load toan bo du lieu Sinh Vien
    def load_sinhvien_data(self):
        # Xoa trang o tim kiem
        self.txt_search_sv.delete(0, tk.END) 
        
        for row in self.tree_sv.get_children():
            self.tree_sv.delete(row)
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT MaSV, HoTen, CONVERT(VARCHAR, NgaySinh, 103), GioiTinh, NganhHoc FROM SinhVien")
            for row in cursor.fetchall():
                self.tree_sv.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4]))
            conn.close()

    # Ham tim kiem Sinh Vien theo tu khoa
    def search_sinhvien_data(self):
        keyword = self.txt_search_sv.get().strip()
        if not keyword:
            messagebox.showinfo("Thong bao", "Vui long nhap tu khoa tim kiem!")
            return
            
        for row in self.tree_sv.get_children():
            self.tree_sv.delete(row)
            
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            # Dung LIKE de tim kiem tuong doi (chua tu khoa) cho ca MaSV va HoTen
            query = """
                SELECT MaSV, HoTen, CONVERT(VARCHAR, NgaySinh, 103), GioiTinh, NganhHoc 
                FROM SinhVien 
                WHERE MaSV LIKE ? OR HoTen LIKE ?
            """
            # Them ky tu % o 2 dau de tim kiem chua chuoi
            search_pattern = f"%{keyword}%" 
            cursor.execute(query, (search_pattern, search_pattern))
            
            rows = cursor.fetchall()
            if not rows:
                messagebox.showinfo("Ket qua", "Khong tim thay sinh vien nao phu hop!")
            else:
                for row in rows:
                    self.tree_sv.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4]))
            conn.close()

    # ---------------------------------------------------------
    # SETUP & LOAD DU LIEU: GIANG VIEN (Giu nguyen nhu cu)
    # ---------------------------------------------------------
    def setup_giangvien_tab(self):
        frame_data = tk.Frame(self.tab_giangvien)
        frame_data.pack(fill='both', expand=True, padx=20, pady=20)
        
        columns = ("MaGV", "HoTen", "ChuyenNganh", "Email", "SoDienThoai", "BoMon")
        self.tree_gv = ttk.Treeview(frame_data, columns=columns, show="headings", height=15)
        self.tree_gv.heading("MaGV", text="Ma GV")
        self.tree_gv.heading("HoTen", text="Ho va Ten")
        self.tree_gv.heading("ChuyenNganh", text="Chuyen Nganh")
        self.tree_gv.heading("Email", text="Email")
        self.tree_gv.heading("SoDienThoai", text="So Dien Thoai")
        self.tree_gv.heading("BoMon", text="Bo Mon")
        
        self.tree_gv.column("MaGV", width=100, anchor=tk.CENTER)
        self.tree_gv.column("SoDienThoai", width=120, anchor=tk.CENTER)
        
        self.tree_gv.pack(fill='both', expand=True)
        
        btn_load = tk.Button(self.tab_giangvien, text="Tai Du Lieu Giang Vien", command=self.load_giangvien_data, bg="#2196F3", fg="white", font=("Arial", 10, "bold"))
        btn_load.pack(pady=10)
        self.load_giangvien_data()

    def load_giangvien_data(self):
        for row in self.tree_gv.get_children():
            self.tree_gv.delete(row)
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT MaGV, HoTen, ChuyenNganh, Email, SoDienThoai, BoMon FROM GiangVien")
            for row in cursor.fetchall():
                self.tree_gv.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4], row[5]))
            conn.close()

    # ---------------------------------------------------------
    # SETUP & LOAD DU LIEU: LOP HOC PHAN (Giu nguyen nhu cu)
    # ---------------------------------------------------------
    def setup_lophocphan_tab(self):
        frame_data = tk.Frame(self.tab_lophocphan)
        frame_data.pack(fill='both', expand=True, padx=20, pady=20)
        
        columns = ("MaLHP", "TenKhoaHoc", "TenGiangVien", "ThoiGianHoc", "DiaDiemHoc")
        self.tree_lhp = ttk.Treeview(frame_data, columns=columns, show="headings", height=15)
        self.tree_lhp.heading("MaLHP", text="Ma LHP")
        self.tree_lhp.heading("TenKhoaHoc", text="Mon Hoc")
        self.tree_lhp.heading("TenGiangVien", text="Giang Vien Phu Trach")
        self.tree_lhp.heading("ThoiGianHoc", text="Thoi Gian")
        self.tree_lhp.heading("DiaDiemHoc", text="Dia Diem")
        
        self.tree_lhp.column("MaLHP", width=100, anchor=tk.CENTER)
        
        self.tree_lhp.pack(fill='both', expand=True)
        
        btn_load = tk.Button(self.tab_lophocphan, text="Tai Danh Sach Lop", command=self.load_lophocphan_data, bg="#FF9800", fg="white", font=("Arial", 10, "bold"))
        btn_load.pack(pady=10)
        self.load_lophocphan_data()

    def load_lophocphan_data(self):
        for row in self.tree_lhp.get_children():
            self.tree_lhp.delete(row)
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            query = """
                SELECT L.MaLHP, K.TenKhoaHoc, G.HoTen, L.ThoiGianHoc, L.DiaDiemHoc
                FROM LopHocPhan L
                JOIN KhoaHoc K ON L.MaKH = K.MaKH
                JOIN GiangVien G ON L.MaGV = G.MaGV
            """
            cursor.execute(query)
            for row in cursor.fetchall():
                self.tree_lhp.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4]))
            conn.close()
# ==========================================
# KHOI CHAY UNG DUNG
# ==========================================
if __name__ == "__main__":
    login_root = tk.Tk()
    app = LoginWindow(login_root)
    login_root.mainloop()