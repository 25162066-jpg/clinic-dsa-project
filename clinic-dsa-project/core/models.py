from dataclasses import dataclass
from typing import Optional


@dataclass
class Patient:
    """Hồ sơ bệnh nhân (dùng chung cho MC1 và các module khác)."""
    patient_id: str          # Mã bệnh nhân / Mã BHYT (khóa duy nhất)
    full_name: str
    phone: str
    dob: str = ""
    medical_history: str = ""


@dataclass
class Visit:
    """Lượt khám bệnh (dùng chung cho MC2, Đạt - Cập nhật khẩn cấp, Nghĩa - Phân luồng)."""
    visit_id: str            # Mã lượt khám (khóa duy nhất)
    patient_id: str          # Liên kết tới Patient
    urgency: int             # Mức độ khẩn cấp: 1 (Thông thường) -> 5 (Nguy kịch)
    timestamp: float         # Thời điểm đăng ký (nhỏ hơn = đến trước, dùng để phá hòa FIFO)
    department_id: str = "NOI"  # Mã chuyên khoa (VD: NOI, NHI, TMH, NGOAI)

    def has_higher_priority_than(self, other: "Visit") -> bool:
        """So sánh độ ưu tiên: urgency cao hơn đứng trước; bằng nhau thì timestamp nhỏ hơn đứng trước."""
        if self.urgency != other.urgency:
            return self.urgency > other.urgency
        return self.timestamp < other.timestamp
