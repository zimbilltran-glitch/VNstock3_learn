# Nhật Ký Thay Đổi (Changelog)

Tất cả các thay đổi đáng chú ý của dự án **vnstock-agent-guide** sẽ được ghi lại trong tập tin này.

## [Unreleased] - Thử Nghiệm Tùy Chỉnh

### 🚀 Tính Năng & Cải Tiến

- **Cấu hình Môi trường Vibe Coding**: Tự động hóa thiết lập .venv và cấu hình VS Code chạy bằng Python ảo.
- **Quản lý API Key**: Chuyển API key lên cấp độ VIP, lưu trữ bảo mật qua file dotenv tại thư mục `User_/.env`.
- **Tái cấu trúc Thư mục**: Quy hoạch toàn bộ file code thử nghiệm, kịch bản gốc vào thư mục mới `New_pro`.
- **Phân Tích Dữ Liệu OHLCV**: Triển khai kịch bản `fetch_vn30_ohlcv.py` cào tự động và lưu trữ lịch sử giá 30 mã VN30 dưới định dạng CSV vào `New_pro/data/ohlcv/`.
- **Phân Tích Kỹ Thuật Trực Quan**: Xây dựng kịch bản biểu đồ mẫu `vnstock_analysis_demo.py` tích hợp Candlestick, SMA20, RSI(14) bằng Plotly.

## [1.1.0] - 02/02/2026

### 🚀 Tính Năng & Cải Tiến

- **Tích hợp Quy trình "Vibe Coding"**: Cập nhật kỹ năng `vnstock-solution-architect` để hỗ trợ tối đa phong cách làm việc "Vibe Coding".
  - Định nghĩa 3 nhóm người dùng rõ ràng: **Người Khám Phá (Explorer)**, **Nhà Phân Tích (Analyst)**, **Chuyên Gia (Expert)**.
  - Triển khai quy trình hỗ trợ 3 giai đoạn: **Khởi tạo** -> **Tinh chỉnh** -> **Gỡ lỗi**.
  - Thêm "Bản đồ hệ sinh thái" để AI chọn đúng thư viện (`vnstock` bản mã nguồn mở miễn phí với `vnstock_data` bản cao cấp).
- **Cải thiện điều hướng AI**:
  - Cập nhật các file hướng dẫn `AGENTS.md`, `CLAUDE.md`, và `GEMINI.md` để tự động trỏ tới tài liệu `setup-and-debug` khi gặp lỗi.
  - Cập nhật câu lệnh copy các file quan trọng vào thư mục dự án của người dùng
  - Bổ sung hướng dẫn xử lý lỗi cụ thể, ưu tiên tham chiếu tài liệu gỡ lỗi thay vì tự đoán.

### 📚 Tài Liệu

- **Module Thiết lập & Gỡ lỗi mới**: Thêm thư mục `docs/setup-and-debug/` vào cấu trúc tài liệu chính trong `README.md` và hướng dẫn cho Agent.
- **Bảng tham chiếu**: Cập nhật bảng "Tra cứu tài liệu" trong tất cả các file hướng dẫn để bao gồm mục Thiết lập & Gỡ lỗi.

### ⚙️ Hệ Thống & Cấu Hình

- Cập nhật `.gitignore` để loại trừ chính xác các file kỹ năng của agent không cần thiết.
- Đồng bộ thông tin phiên bản (v1.1) trên toàn bộ hệ thống tài liệu.

## [1.0.9] - 31/01/2026

### 📚 Tài Liệu

- **Cập nhật vnstock-data**: Làm mới tài liệu cho các module dữ liệu nâng cao trong thư mục `docs/vnstock-data`.
- **Demo Quickstart**: Bổ sung hình ảnh minh họa giao diện Colab vào notebook hướng dẫn nhanh để người dùng dễ hình dung.
- **Sửa lỗi README**: Điều chỉnh đường dẫn lệnh copy trong hướng dẫn cài đặt để khớp với cấu trúc thư mục thực tế.
