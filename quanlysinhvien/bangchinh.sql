-- =========================================================
-- TAO CO SO DU LIEU
-- =========================================================
CREATE DATABASE QuanLySinhVien;
GO

USE QuanLySinhVien;
GO

-- =========================================================
-- XOA BANG NEU DA TON TAI (DE CO THE CHAY LAI SCRIPT NHIEU LAN)
-- Luu y: Phai xoa cac bang con (chua khoa ngoai) truoc
-- =========================================================
DROP TABLE IF EXISTS KetQuaHocTap;
DROP TABLE IF EXISTS GiangVien_KhoaHoc;
DROP TABLE IF EXISTS LopHocPhan;
DROP TABLE IF EXISTS SinhVien;
DROP TABLE IF EXISTS GiangVien;
DROP TABLE IF EXISTS KhoaHoc;
GO

-- =========================================================
-- TAO CAC BANG DANH MUC (BANG DOC LAP / BANG 1 PHIA)
-- =========================================================

-- 1. Bang KhoaHoc
CREATE TABLE KhoaHoc (
    MaKH VARCHAR(20) PRIMARY KEY,
    TenKhoaHoc VARCHAR(100) NOT NULL,
    MoTa TEXT,
    SoTinChi INT CHECK (SoTinChi > 0)
);
GO

-- 2. Bang GiangVien
CREATE TABLE GiangVien (
    MaGV VARCHAR(20) PRIMARY KEY,
    HoTen VARCHAR(100) NOT NULL,
    ChuyenNganh VARCHAR(100),
    Email VARCHAR(100) UNIQUE,
    SoDienThoai VARCHAR(15),
    BoMon VARCHAR(100)
);
GO

-- 3. Bang SinhVien
CREATE TABLE SinhVien (
    MaSV VARCHAR(20) PRIMARY KEY,
    HoTen VARCHAR(100) NOT NULL,
    NgaySinh DATE,
    GioiTinh VARCHAR(10),
    DiaChi VARCHAR(255),
    Email VARCHAR(100) UNIQUE,
    SoDienThoai VARCHAR(15),
    NganhHoc VARCHAR(100),
    NamNhapHoc INT,
    TrangThaiHocTap VARCHAR(50)
);
GO

-- =========================================================
-- TAO CAC BANG GIAO DICH / TRUNG GIAN (BANG N PHIA)
-- =========================================================

-- 4. Bang LopHocPhan
CREATE TABLE LopHocPhan (
    MaLHP VARCHAR(20) PRIMARY KEY,
    MaKH VARCHAR(20),
    MaGV VARCHAR(20),
    ThoiGianHoc VARCHAR(100),
    DiaDiemHoc VARCHAR(100),
    -- Trong SQL Server, dung NO ACTION thay the cho chuc nang cua RESTRICT
    CONSTRAINT FK_LHP_KhoaHoc FOREIGN KEY (MaKH) 
        REFERENCES KhoaHoc(MaKH) 
        ON UPDATE CASCADE ON DELETE NO ACTION,
    CONSTRAINT FK_LHP_GiangVien FOREIGN KEY (MaGV) 
        REFERENCES GiangVien(MaGV) 
        ON UPDATE CASCADE ON DELETE NO ACTION
);
GO

-- 5. Bang GiangVien_KhoaHoc
-- (Phan cong giang vien giang day khoa hoc)
CREATE TABLE GiangVien_KhoaHoc (
    MaGV VARCHAR(20),
    MaKH VARCHAR(20),
    PRIMARY KEY (MaGV, MaKH),
    CONSTRAINT FK_GVKH_GiangVien FOREIGN KEY (MaGV) 
        REFERENCES GiangVien(MaGV) 
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT FK_GVKH_KhoaHoc FOREIGN KEY (MaKH) 
        REFERENCES KhoaHoc(MaKH) 
        ON UPDATE CASCADE ON DELETE CASCADE
);
GO

-- 6. Bang KetQuaHocTap
CREATE TABLE KetQuaHocTap (
    MaSV VARCHAR(20),
    MaLHP VARCHAR(20),
    DiemSo DECIMAL(4,2) CHECK (DiemSo >= 0 AND DiemSo <= 10),
    XepLoai VARCHAR(20),
    PRIMARY KEY (MaSV, MaLHP),
    CONSTRAINT FK_KQHT_SinhVien FOREIGN KEY (MaSV) 
        REFERENCES SinhVien(MaSV) 
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT FK_KQHT_LopHocPhan FOREIGN KEY (MaLHP) 
        REFERENCES LopHocPhan(MaLHP) 
        ON UPDATE CASCADE ON DELETE CASCADE
);
GO