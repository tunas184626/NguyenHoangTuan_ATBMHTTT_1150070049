# CUBE-DSS-CLI — Công cụ hỗ trợ ra quyết định xếp hạng khả năng chống chịu mạng (AHP)

Dự án gọn nhẹ viết bằng Python chuẩn (không cần cài thêm thư viện ngoài), gồm 2 tệp chính:
* `du_lieu.json`: Danh sách 8 ô trọng yếu của doanh nghiệp mẫu và bảng so sánh tiêu chí AHP.
* `dss_cli.py`: Chương trình tính trọng số AHP, kiểm tra tỷ số nhất quán (`CR < 0,10`) và xếp hạng ô yếu, nguy hiểm nhất theo tổng điểm có trọng số.

## Cách chạy (mở PowerShell trong thư mục `cube-dss-cli`)

```powershell
# 1. Tính trọng số AHP và kiểm tra độ nhất quán (CR = 0.0115 < 0.10)
python dss_cli.py ahp

# 2. Thử trường hợp so sánh mâu thuẫn (CR >= 0.10) để xem cảnh báo
python dss_cli.py ahp --loi

# 3. Xếp hạng ưu tiên 8 ô trọng yếu và xem đề xuất xử lý Top 3
python dss_cli.py xephang

# 4. Nhập trực tiếp mức độ quan trọng giữa các tiêu chí khi demo
python dss_cli.py nhaptay
```
