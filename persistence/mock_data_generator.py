"""
[NHẬT] Script sinh dữ liệu giả lập (10.000 và 100.000 bản ghi) phục vụ test và benchmark.
"""
import csv
import os
import random


def generate_mock_patients(count: int, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    ho = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Đặng", "Bùi"]
    dem = ["Văn", "Thị", "Minh", "Hoàng", "Ngọc", "Quốc", "Thanh", "Gia"]
    ten = ["An", "Bình", "Cường", "Dung", "Huy", "Khoa", "Linh", "Nam", "Phúc", "Trang"]

    with open(output_path, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["patient_id", "full_name", "phone", "dob", "medical_history"])
        for i in range(1, count + 1):
            pid = f"BN{i:06d}"
            name = f"{random.choice(ho)} {random.choice(dem)} {random.choice(ten)}"
            phone = f"09{random.randint(10000000, 99999999)}"
            writer.writerow([pid, name, phone, "1995-01-01", "Không có"])

    print(f"Đã sinh {count} hồ sơ bệnh nhân tại: {output_path}")


if __name__ == "__main__":
    generate_mock_patients(10000, "data/patients_10k.csv")
    generate_mock_patients(100000, "data/patients_100k.csv")
