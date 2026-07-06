-- =========================================================
-- NAP DU LIEU MAU CHO CAC BANG CON LAI
-- =========================================================
USE QuanLySinhVien;
GO

-- 1. THEM DU LIEU KHOA HOC (5 Mon hoc)
INSERT INTO KhoaHoc (MaKH, TenKhoaHoc, MoTa, SoTinChi) VALUES
('KH001', 'Cau truc du lieu va Giai thuat', 'Hoc ve Binary Search Tree, Stacks, Hash Tables', 3),
('KH002', 'Toi uu hoa thuat toan', 'Nghien cuu cac thuat toan A*, Dijkstra, Prim, TSP', 3),
('KH003', 'Co so du lieu', 'Thiet ke mo hinh ERD, chuan hoa du lieu, SQL', 3),
('KH004', 'Lap trinh Python co ban', 'Ngon ngu Python va ung dung trong phan mem', 2),
('KH005', 'Tieng Anh giao tiep (IELTS)', 'Phat trien ky nang Writing va Speaking', 3);
GO

-- 2. THEM DU LIEU GIANG VIEN (4 Giang vien)
INSERT INTO GiangVien (MaGV, HoTen, ChuyenNganh, Email, SoDienThoai, BoMon) VALUES
('GV001', 'PGS.TS. Nguyen Van Toan', 'Khoa hoc may tinh', 'toan.nv@uth.edu.vn', '0911222333', 'Cong nghe thong tin'),
('GV002', 'ThS. Le Thi Mai', 'He thong thong tin', 'mai.lt@uth.edu.vn', '0988777666', 'Cong nghe thong tin'),
('GV003', 'TS. Tran Minh Hoang', 'Ky thuat phan mem', 'hoang.tm@uth.edu.vn', '0901001001', 'Cong nghe thong tin'),
('GV004', 'ThS. Pham Nhat Vu', 'Ngon ngu Anh', 'vu.pn@uth.edu.vn', '0933444555', 'Ngoai ngu');
GO

-- 3. PHAN CONG GIANG VIEN - KHOA HOC
INSERT INTO GiangVien_KhoaHoc (MaGV, MaKH) VALUES
('GV001', 'KH001'), ('GV001', 'KH002'), -- Thay Toan day CTDL va Toi uu
('GV002', 'KH003'),                     -- Co Mai day CSDL
('GV003', 'KH004'),                     -- Thay Hoang day Python
('GV004', 'KH005');                     -- Thay Vu day Tieng Anh
GO

-- 4. THEM LOP HOC PHAN (Mo 4 lop cho hoc ky nay)
INSERT INTO LopHocPhan (MaLHP, MaKH, MaGV, ThoiGianHoc, DiaDiemHoc) VALUES
('LHP2401', 'KH001', 'GV001', 'Thu 2, Tiet 1-3', 'Phong A101'),
('LHP2402', 'KH002', 'GV001', 'Thu 3, Tiet 4-6', 'Phong B205'),
('LHP2403', 'KH003', 'GV002', 'Thu 4, Tiet 7-9', 'Phong C302'),
('LHP2404', 'KH004', 'GV003', 'Thu 5, Tiet 1-3', 'Phong Lab 01');
GO

-- 5. THEM KET QUA HOC TAP (Nhap diem cho mot so sinh vien)
-- Gia su SV001 den SV005 dang ky mon Cau truc du lieu (LHP2401)
INSERT INTO KetQuaHocTap (MaSV, MaLHP, DiemSo, XepLoai) VALUES
('SV001', 'LHP2401', 9.5, 'Xuat sac'),
('SV002', 'LHP2401', 8.0, 'Gioi'),
('SV003', 'LHP2401', 6.5, 'Kha'),
('SV004', 'LHP2401', 5.0, 'Trung binh'),
('SV005', 'LHP2401', 8.5, 'Gioi');

-- Gia su SV001, SV006, SV007 dang ky mon Toi uu hoa (LHP2402)
INSERT INTO KetQuaHocTap (MaSV, MaLHP, DiemSo, XepLoai) VALUES
('SV001', 'LHP2402', 9.0, 'Xuat sac'),
('SV006', 'LHP2402', 7.5, 'Kha'),
('SV007', 'LHP2402', 8.5, 'Gioi');

-- Gia su mot nhom khac dang ky CSDL (LHP2403)
INSERT INTO KetQuaHocTap (MaSV, MaLHP, DiemSo, XepLoai) VALUES
('SV008', 'LHP2403', 7.0, 'Kha'),
('SV009', 'LHP2403', 9.0, 'Xuat sac'),
('SV010', 'LHP2403', 4.5, 'Yeu');
GO