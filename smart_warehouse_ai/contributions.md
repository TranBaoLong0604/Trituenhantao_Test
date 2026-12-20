# Phân công và minh chứng đóng góp

**Học phần:** Trí tuệ nhân tạo (INT3401 7)
**Đề tài:** Smart Warehouse AI Challenge – Tối ưu hóa điều hướng kho hàng với BFS + Replanning và A* Manhattan
**Nhóm:** [XX]

## 1. Thành viên

| STT | Họ và tên | MSSV | Vai trò chính |
|---|---|---|---|
| 1 | Trần Bảo Long | 24020211 | Cài đặt BFS thuần (v1) và BFS + Replanning (main); chạy thí nghiệm, xuất kết quả; vẽ biểu đồ, so sánh và đánh giá phương pháp |
| 2 | Nguyễn Tuấn Linh | 24020202 | Cài đặt A* + Manhattan (v2); làm báo cáo; chuẩn bị nội dung thuyết trình |


## 2. Bảng phân công chi tiết

| Hạng mục | Người thực hiện | Sản phẩm / minh chứng |
|---|---|---|
| Cài đặt BFS thuần (v1, baseline) | Trần Bảo Long | Phần BFS trong `ex_agent\agent_BFS_v1.py` |
| Cài đặt BFS + Replanning (main) | Trần Bảo Long  | Phần BFS + tái lập kế hoạch trong `agent.py` |
| Cài đặt A* + Manhattan (v2) | Nguyễn Tuấn Linh | Phần A* + Manhattan trong `ex_agent\agent_v2` |
| Chạy đánh giá cả 3 phiên bản (3 bản đồ × 30 seed, slip = 0,2) | Trần Bảo Long | `results/result_v1.json`, `result_main.json`, `result_v2.json` và `log_v1.txt`, `log_main.txt`, `log_v2.txt` |
| Vẽ biểu đồ so sánh | Trần Bảo Long  | `results/01_tong_quan.png` đến `06_v1_that_bai_va_histogram.png` |
| So sánh kết quả, đánh giá điểm mạnh và điểm yếu của từng phương pháp | Trần Bảo Long | Slide so sánh và slide đánh giá trong báo cáo |
| Viết báo cáo (`slide_report.pdf`) |Nguyễn Tuấn Linh | `slide_report.pdf` |
| Chuẩn bị nội dung thuyết trình | Nguyễn Tuấn Linh| Nội dung nói cho từng slide |
| Tổng hợp `contributions.md` và đóng gói file nộp | Trần Bảo Long | `AI_Warehouse_Group3.zip` |

## 3. Kiểm thử chéo

Đề yêu cầu mỗi thành viên phải trực tiếp viết code hoặc script kiểm thử, và kiểm thử chéo ít nhất một phần do người khác lập trình. Đề xuất như sau, cần các thành viên xác nhận:

| Người kiểm thử | Phần được kiểm thử | Nội dung kiểm thử | Minh chứng |
|---|---|---|---|
| Nguyễn Tuấn Linh | BFS thuần và BFS + Replanning | Chạy lại `evaluate.py`, đối chiếu số liệu với `results/` | [Ghi lại kết quả, ngày chạy] |
| Nguyễn Tuấn Linh | A* + Manhattan | Chạy `python -m unittest discover -s tests -v` và `evaluate.py` cho v2, đối chiếu với `result_v2.json` | [Ghi lại kết quả, ngày chạy] |
| Trần Bảo Long | A* + Manhattan | Kiểm tra đường đi A* ngắn nhất, so với BFS trên các bản đồ không trượt | [Ghi lại kết quả, ngày chạy] |


## 4. Kết quả chính của nhóm

Điều kiện: 3 bản đồ × 30 seed = 90 episode, `slip_probability = 0,2`.

| Phiên bản | Tỉ lệ thành công | Reward TB | Số bước TB | Bước TB (khi thắng) |
|---|---|---|---|---|
| v1: BFS thuần | 14,44% (13/90) | −38,168 | 88,98 | 23,69 |
| main: BFS + Replanning | 100% (90/90) | 11,032 | 19,12 | 19,12 |
| v2: A* + Manhattan | 100% (90/90) | 11,061 | 19,17 | 19,17 |

## 5. Minh chứng đóng góp (điền bổ sung)
Link repository: https://github.com/TranBaoLong0604/Trituenhantao_Test.git 

## 6. Cam kết

- Mọi thành viên hiểu giải pháp chung, có thể giải thích mã nguồn, thay đổi tham số và nhận xét kết quả khi vấn đáp.
- Không chỉnh sửa `core/` hoặc `web/` để thay đổi luật mô phỏng hay kết quả đánh giá.
