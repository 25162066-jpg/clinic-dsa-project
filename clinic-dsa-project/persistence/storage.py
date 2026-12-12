"""
[NHẬT] Tầng Persistence: CHỈ dùng để nạp (load) khi khởi động và lưu (save) ra file CSV/JSON.
TUYỆT ĐỐI KHÔNG viết logic tìm kiếm, lọc hay sắp xếp ở đây.
"""
import csv
from typing import List
from core.models import Patient


def load_patients_csv(filepath: str) -> List[Patient]:
    patients: List[Patient] = []
    with open(filepath, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            patients.append(Patient(
                patient_id=row["patient_id"],
                full_name=row["full_name"],
                phone=row["phone"],
                dob=row.get("dob", ""),
                medical_history=row.get("medical_history", "")
            ))
    return patients


def save_patients_csv(filepath: str, patients: List[Patient]) -> None:
    with open(filepath, mode="w", encoding="utf-8", newline="") as f:
        fieldnames = ["patient_id", "full_name", "phone", "dob", "medical_history"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for p in patients:
            writer.writerow({
                "patient_id": p.patient_id,
                "full_name": p.full_name,
                "phone": p.phone,
                "dob": p.dob,
                "medical_history": p.medical_history
            })
