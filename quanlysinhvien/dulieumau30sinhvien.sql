-- =========================================================
-- THEM DU LIEU MAU CHO BANG SINH VIEN (30 DONG)
-- =========================================================
USE QuanLySinhVien;
GO

INSERT INTO SinhVien (MaSV, HoTen, NgaySinh, GioiTinh, DiaChi, Email, SoDienThoai, NganhHoc, NamNhapHoc, TrangThaiHocTap)
VALUES
('SV001', 'Cao Huynh Nguyen Tuan', '2005-08-15', 'Nam', 'Ho Chi Minh', 'tuan.chn@uth.edu.vn', '0900000001', 'Cong nghe thong tin', 2024, 'Dang hoc'),
('SV002', 'Tran Thi Binh', '2004-02-20', 'Nu', 'Dong Nai', 'binh.tt@uth.edu.vn', '0900000002', 'Khoa hoc may tinh', 2023, 'Dang hoc'),
('SV003', 'Le Hoang Cuong', '2005-03-10', 'Nam', 'Binh Duong', 'cuong.lh@uth.edu.vn', '0900000003', 'He thong thong tin', 2024, 'Dang hoc'),
('SV004', 'Pham My Dung', '2003-11-25', 'Nu', 'Ho Chi Minh', 'dung.pm@uth.edu.vn', '0900000004', 'Cong nghe thong tin', 2023, 'Bao luu'),
('SV005', 'Hoang Van Tuan', '2004-07-08', 'Nam', 'Long An', 'tuan.hv@uth.edu.vn', '0900000005', 'An toan thong tin', 2023, 'Dang hoc'),
('SV006', 'Vu Thi Kieu', '2005-09-12', 'Nu', 'Tien Giang', 'kieu.vt@uth.edu.vn', '0900000006', 'Khoa hoc may tinh', 2024, 'Dang hoc'),
('SV007', 'Dang Dinh Khoa', '2004-01-30', 'Nam', 'Vung Tau', 'khoa.dd@uth.edu.vn', '0900000007', 'Cong nghe thong tin', 2023, 'Dang hoc'),
('SV008', 'Bui Thi Lan', '2005-05-18', 'Nu', 'Ho Chi Minh', 'lan.bt@uth.edu.vn', '0900000008', 'He thong thong tin', 2024, 'Dang hoc'),
('SV009', 'Do Minh Tri', '2003-08-22', 'Nam', 'Ben Tre', 'tri.dm@uth.edu.vn', '0900000009', 'Khoa hoc may tinh', 2023, 'Dang hoc'),
('SV010', 'Ngo Thanh Tu', '2005-12-05', 'Nu', 'Ho Chi Minh', 'tu.nt@uth.edu.vn', '0900000010', 'Cong nghe thong tin', 2024, 'Dang hoc'),
('SV011', 'Duong Hai Dang', '2004-04-14', 'Nam', 'Binh Thuan', 'dang.dh@uth.edu.vn', '0900000011', 'An toan thong tin', 2023, 'Dang hoc'),
('SV012', 'Ly Nha Ky', '2005-10-09', 'Nu', 'Ho Chi Minh', 'ky.ln@uth.edu.vn', '0900000012', 'Cong nghe thong tin', 2024, 'Dang hoc'),
('SV013', 'Phan Thanh Son', '2004-06-25', 'Nam', 'Dong Nai', 'son.pt@uth.edu.vn', '0900000013', 'He thong thong tin', 2023, 'Bao luu'),
('SV014', 'Mai Thu Ha', '2005-02-28', 'Nu', 'Can Tho', 'ha.mt@uth.edu.vn', '0900000014', 'Khoa hoc may tinh', 2024, 'Dang hoc'),
('SV015', 'Truong Quoc Bao', '2004-09-17', 'Nam', 'Ho Chi Minh', 'bao.tq@uth.edu.vn', '0900000015', 'Cong nghe thong tin', 2023, 'Dang hoc'),
('SV016', 'Vo Ngoc Anh', '2005-11-11', 'Nu', 'Binh Duong', 'anh.vn@uth.edu.vn', '0900000016', 'An toan thong tin', 2024, 'Dang hoc'),
('SV017', 'Lam Chi Khang', '2004-03-03', 'Nam', 'Ho Chi Minh', 'khang.lc@uth.edu.vn', '0900000017', 'Cong nghe thong tin', 2023, 'Dang hoc'),
('SV018', 'Dinh Quynh Nhu', '2005-07-21', 'Nu', 'Tay Ninh', 'nhu.dq@uth.edu.vn', '0900000018', 'Khoa hoc may tinh', 2024, 'Dang hoc'),
('SV019', 'Ta Quang Thang', '2004-12-19', 'Nam', 'Ho Chi Minh', 'thang.tq@uth.edu.vn', '0900000019', 'He thong thong tin', 2023, 'Dang hoc'),
('SV020', 'Chau Bao Ngoc', '2005-01-08', 'Nu', 'Long An', 'ngoc.cb@uth.edu.vn', '0900000020', 'Cong nghe thong tin', 2024, 'Dang hoc'),
('SV021', 'Kieu Minh Tuan', '2004-05-27', 'Nam', 'Ho Chi Minh', 'tuan.km@uth.edu.vn', '0900000021', 'An toan thong tin', 2023, 'Dang hoc'),
('SV022', 'Trinh Tu Uyen', '2005-08-14', 'Nu', 'Binh Duong', 'uyen.tt@uth.edu.vn', '0900000022', 'Cong nghe thong tin', 2024, 'Dang hoc'),
('SV023', 'Ton That Tuan', '2004-10-31', 'Nam', 'Ho Chi Minh', 'tuan.tt@uth.edu.vn', '0900000023', 'Khoa hoc may tinh', 2023, 'Dang hoc'),
('SV024', 'Hua Vy Vy', '2005-04-04', 'Nu', 'Dong Thap', 'vy.hv@uth.edu.vn', '0900000024', 'He thong thong tin', 2024, 'Bao luu'),
('SV025', 'Doan Chinh Thuan', '2003-09-02', 'Nam', 'Ho Chi Minh', 'thuan.dc@uth.edu.vn', '0900000025', 'Cong nghe thong tin', 2023, 'Dang hoc'),
('SV026', 'Thach Thu Thao', '2005-06-16', 'Nu', 'Soc Trang', 'thao.tt@uth.edu.vn', '0900000026', 'Khoa hoc may tinh', 2024, 'Dang hoc'),
('SV027', 'To Huu Dat', '2004-11-20', 'Nam', 'Ho Chi Minh', 'dat.th@uth.edu.vn', '0900000027', 'Cong nghe thong tin', 2023, 'Dang hoc'),
('SV028', 'Mac Hong Quan', '2005-02-14', 'Nam', 'Binh Phuoc', 'quan.mh@uth.edu.vn', '0900000028', 'An toan thong tin', 2024, 'Dang hoc'),
('SV029', 'Phi Phuong Anh', '2004-08-05', 'Nu', 'Ho Chi Minh', 'anh.pp@uth.edu.vn', '0900000029', 'He thong thong tin', 2023, 'Dang hoc'),
('SV030', 'Bach Kien Tu', '2005-12-25', 'Nam', 'Vung Tau', 'tu.bk@uth.edu.vn', '0900000030', 'Cong nghe thong tin', 2024, 'Dang hoc');
GO