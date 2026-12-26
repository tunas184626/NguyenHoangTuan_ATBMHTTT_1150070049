# Hệ Hỗ Trợ Ra Quyết Định Đánh Giá và Xếp Hạng Ưu Tiên Khả Năng Chống Chịu Mạng (Cyber Resilience Cube + AHP)

Đồ án cuối kỳ học phần **An toàn hệ thống thông tin** — Trường Đại học Tài nguyên và Môi trường TP.HCM (HCMUNRE).

- **Sinh viên thực hiện:** Nguyễn Hoàng Tuấn (`1150070049`)
- **Lớp:** `11TTMT` — **Khóa:** `2022–2026`
- **Giảng viên hướng dẫn:** TS. Phạm Trọng Huynh
- **Tài liệu nền tảng (DOI chính thức):** Hilger, R. P. (2026). *From cybersecurity to cyber resilience: a systemic and scalable approach for improving resilience and adaptive capacity.* Journal of Cybersecurity, 12(1), 1–10. `https://doi.org/10.1093/cybsec/tyag011`

---

## 1. Cấu trúc thư mục

```text
.
├── cube-dss-cli/
│   ├── dss_cli.py          # Chương trình Python tính trọng số AHP, kiểm định CR và xếp hạng 8 ô
│   ├── du_lieu.json        # Dữ liệu kịch bản doanh nghiệp mẫu (4 tiêu chí, 2 ma trận AHP, 8 ô)
│   └── README.md           # Hướng dẫn chạy nhanh chương trình
├── figures/                # Toàn bộ 7 hình ảnh, sơ đồ và biểu đồ đối chiếu với báo cáo Word
│   ├── hinh_3_1_mo_hinh_khoi.png
│   ├── hinh_3_2_quy_trinh.png
│   ├── hinh_3_3_cay_phan_cap_ahp.png
│   ├── hinh_4_1_bieu_do_so_sanh.png
│   ├── hinh_4_2_ket_qua_xep_hang.png
│   ├── hinh_4_3_phan_ra_dong_gop.png
│   └── hinh_4_4_kiem_tra_loi.png
├── docs/
│   ├── tyag011.pdf                       # Bài báo gốc của Hilger (2026)
│   └── kich_ban_thuyet_trinh_cuoi_ky.md  # Kịch bản thuyết trình cuối kỳ
└── slides/
    └── 1150070049_NguyenHoangTuan_11TTMT_BCCK_DoAn.pptx  # Slide báo cáo cuối kỳ
```

---

## 2. Yêu cầu môi trường & cách chạy chương trình

Chương trình viết bằng **Python 3.10+** thuần thư viện chuẩn (không cần cài đặt thêm thư viện ngoài).

```powershell
# Tải mã nguồn về máy
git clone https://github.com/tunas184626/NguyenHoangTuan_ATBMHTTT_1150070049.git
cd NguyenHoangTuan_ATBMHTTT_1150070049/cube-dss-cli

# 1. Tính trọng số AHP và kiểm tra tỷ số nhất quán (CR = 0.0115 < 0.10 - Hợp lệ)
python dss_cli.py ahp

# 2. Kiểm thử trường hợp bảng so sánh cặp bị mâu thuẫn (CR = 1.7619 >= 0.10 - Cảnh báo)
python dss_cli.py ahp --loi

# 3. Xếp hạng ưu tiên 8 ô trọng yếu và đề xuất 3 ô cần xử lý trước
python dss_cli.py xephang

# 4. Nhập trực tiếp mức độ ưu tiên giữa các tiêu chí từ bàn phím
python dss_cli.py nhaptay
```

---

## 3. Tóm tắt kết quả thực nghiệm chính

- **Trọng số AHP (`CR = 0,0115 < 0,10`):**
  - `C1` (Ảnh hưởng hoạt động cốt lõi): **46,6%**
  - `C2` (Mức độ thiếu hụt hiện tại): **27,7%**
  - `C3` (Nguy cơ lan truyền sự cố): **16,1%**
  - `C4` (Tính khả thi triển khai): **9,6%**
- **Nhóm Ưu tiên cao (Xử lý ngay, điểm ≥ 4,20):**
  1. `Ô1` – Chuẩn bị / Hệ sinh thái / Kỹ thuật: **4,712**
  2. `Ô5` – Phục hồi / Hệ thống / Kỹ thuật: **4,466**
  3. `Ô3` – Chống chịu / Hệ thống / Kỹ thuật: **4,435**
