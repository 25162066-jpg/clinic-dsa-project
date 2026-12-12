"""
[NHẬT - MC1] Tự cài đặt Hash Table từ đầu (không dùng dict có sẵn của Python làm lõi).
Nhiệm vụ: Tra cứu, thêm, xóa hồ sơ bệnh nhân theo mã bệnh nhân (patient_id).
"""
from typing import Any, Optional


class HashTable:
    def __init__(self, initial_capacity: int = 16, load_factor_threshold: float = 0.7):
        self.capacity = initial_capacity
        self.load_factor_threshold = load_factor_threshold
        self.size = 0
        # TODO (Nhật): Khởi tạo mảng buckets (chaining hoặc open addressing)
        self.buckets = [[] for _ in range(self.capacity)]

    def _hash(self, key: str) -> int:
        # TODO (Nhật): Viết hàm băm tự cài đặt
        raise NotImplementedError("Nhật cần cài đặt hàm _hash()")

    def _rehash(self) -> None:
        # TODO (Nhật): Nhân đôi capacity và phân bổ lại phần tử khi vượt load_factor
        raise NotImplementedError("Nhật cần cài đặt hàm _rehash()")

    def put(self, key: str, value: Any) -> None:
        # TODO (Nhật): Thêm mới hoặc cập nhật giá trị theo key
        raise NotImplementedError("Nhật cần cài đặt hàm put()")

    def get(self, key: str) -> Optional[Any]:
        # TODO (Nhật): Tra cứu theo key, trả về None nếu không tồn tại
        raise NotImplementedError("Nhật cần cài đặt hàm get()")

    def delete(self, key: str) -> bool:
        # TODO (Nhật): Xóa theo key, trả về True nếu xóa thành công
        raise NotImplementedError("Nhật cần cài đặt hàm delete()")
