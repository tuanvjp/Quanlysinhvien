USE QuanLySinhVien;
GO

CREATE TABLE TaiKhoan (
    TenDangNhap VARCHAR(50) PRIMARY KEY,
    MatKhau VARCHAR(255) NOT NULL,
    VaiTro VARCHAR(50)
);
GO

-- Tao tai khoan mac dinh de test (User: admin, Pass: 123456)
INSERT INTO TaiKhoan (TenDangNhap, MatKhau, VaiTro) 
VALUES ('admin', '123456', 'Quan Tri Vien');
GO