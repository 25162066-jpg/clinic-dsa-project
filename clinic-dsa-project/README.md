# Clinic DSA Project — Hệ thống Hàng đợi & Hồ sơ Bệnh nhân Phòng khám

Đồ án nhóm học phần **Cấu trúc Dữ liệu và Giải thuật (DASA230179)**.

## 1. Kiến trúc 3 tầng
- `presentation/` — **Tầng Giao diện (CLI):** Chỉ nhận input và hiển thị output, không chứa logic DSA.
- `core/` — **Tầng DSA Core:** Chứa toàn bộ cấu trúc dữ liệu tự cài đặt và xử lý 5 yêu cầu nghiệp vụ.
- `persistence/` — **Tầng Lưu trữ:** Chỉ nạp (load) khi khởi động và lưu (save) ra file CSV/JSON, không thực hiện truy vấn.

## 2. Phân công thành viên & File sở hữu
| Thành viên | Yêu cầu sở hữu | File code chính |
| :--- | :--- | :--- |
| **Khoa** (Nhóm trưởng) | MC2 — Gọi ca khẩn cấp nhất | `core/binary_heap.py`, `core/clinic_engine.py` |
| **Nhật** | MC1 — Tra cứu hồ sơ + Persistence | `core/hash_table.py`, `persistence/storage.py`, `persistence/mock_data_generator.py` |
| **Đạt** | YC1 (Xung đột) — Cập nhật khẩn cấp + Benchmark | `core/indexed_heap.py`, `tests/benchmark.py` |
| **Đăng** | YC2 — Autocomplete + Test & AI-audit | `core/trie.py`, `tests/test_core.py` |
| **Nghĩa** | YC3 — Phân luồng khoa + CLI | `core/department_router.py`, `presentation/cli.py` |

## 3. Cách chạy chương trình
```bash
python main.py
```

## 4. Quy tắc làm việc trên GitHub Desktop
1. Mỗi người chỉ sửa đúng file thuộc phần mình sở hữu để tránh xung đột code.
2. Luôn bấm **Fetch origin / Pull origin** trước khi bắt đầu code và trước khi **Push origin**.
3. Ghi rõ tên mình trong nội dung commit (ví dụ: `Khoa: hoan thien sift_up va sift_down`).
