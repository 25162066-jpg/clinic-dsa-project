"""
[ĐẠT - YC TỰ CHỌN 1 / XUNG ĐỘT CHÍNH] Indexed Binary Heap.
Kết hợp Binary Heap (duy trì ưu tiên) + Hash Table pos_map (lưu visit_id -> index trong mảng heap)
để cập nhật mức độ khẩn cấp trong O(log N) và xóa một lượt khám bất kỳ trong O(log N).
"""
from typing import Optional
from core.binary_heap import BinaryHeap
from core.hash_table import HashTable
from core.models import Visit


class IndexedBinaryHeap(BinaryHeap):
    def __init__(self):
        super().__init__()
        # Ánh xạ visit_id -> vị trí index hiện tại trong self.heap
        self.pos_map = HashTable()

    def update_urgency(self, visit_id: str, new_urgency: int) -> bool:
        """Cập nhật mức độ khẩn cấp của bệnh nhân đang chờ và điều chỉnh lại vị trí."""
        # TODO (Đạt): Tra index từ self.pos_map -> sửa urgency -> gọi _sift_up hoặc _sift_down
        raise NotImplementedError("Đạt cần cài đặt hàm update_urgency()")

    def remove_by_id(self, visit_id: str) -> Optional[Visit]:
        """Xóa một lượt khám bất kỳ theo visit_id (hỗ trợ Nghĩa khi chuyển khoa)."""
        # TODO (Đạt): Tra index -> hoán đổi với phần tử cuối -> xóa -> khôi phục tính chất heap
        raise NotImplementedError("Đạt cần cài đặt hàm remove_by_id()")
