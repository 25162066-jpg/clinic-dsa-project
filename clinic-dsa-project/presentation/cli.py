"""
[NGHĨA] Tầng Presentation (CLI): Chỉ nhận input từ người dùng và gọi ClinicEngine.
"""
from core.clinic_engine import ClinicEngine


def run_cli():
    engine = ClinicEngine()
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ PHÒNG KHÁM (DSA ENGINE) ===")
        print("1. Tra cứu hồ sơ bệnh nhân theo mã (MC1 - Nhật)")
        print("2. Tiếp nhận & Gọi ca khẩn cấp nhất (MC2 - Khoa)")
        print("3. Cập nhật mức độ khẩn cấp (YC1 - Đạt)")
        print("4. Gợi ý tự động thuốc / bệnh nhân (YC2 - Đăng)")
        print("5. Phân luồng & Chuyển khoa (YC3 - Nghĩa)")
        print("0. Thoát")

        choice = input("Chọn chức năng: ").strip()
        if choice == "0":
            print("Tạm biệt!")
            break
        else:
            print(f"[Chức năng {choice}] Đang chờ tích hợp ở Ngày 5...")
