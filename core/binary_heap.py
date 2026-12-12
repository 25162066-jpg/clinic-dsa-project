"""
[KHOA - MC2] Tự cài đặt Max Binary Heap từ đầu cho hàng chờ ưu tiên.
Nhiệm vụ: Thêm lượt khám (push), gọi ca khẩn cấp nhất (pop), xem trước (peek).
"""
from typing import List, Optional
from core.models import Visit


class BinaryHeap:
    def __init__(self):
        self.heap: List[Visit] = []

    def __len__(self) -> int:
        return len(self.heap)

    def is_empty(self) -> bool:
        return len(self.heap) == 0

    def peek(self) -> Optional[Visit]:
        """Xem trước ca ưu tiên cao nhất mà không xóa khỏi hàng chờ."""
        if self.is_empty():
            return None
        return self.heap[0]

    def push(self, visit: Visit) -> None:
        # TODO (Khoa): Thêm visit vào cuối mảng và gọi _sift_up
        raise NotImplementedError("Khoa cần cài đặt hàm push()")

    def pop(self) -> Optional[Visit]:
        # TODO (Khoa): Lấy phần tử đầu, đưa phần tử cuối lên đầu và gọi _sift_down
        raise NotImplementedError("Khoa cần cài đặt hàm pop()")

    def _sift_up(self, idx: int) -> None:
        # TODO (Khoa): Đẩy phần tử lên đúng vị trí dựa trên visit.has_higher_priority_than()
        raise NotImplementedError("Khoa cần cài đặt hàm _sift_up()")

    def _sift_down(self, idx: int) -> None:
        # TODO (Khoa): Đẩy phần tử xuống đúng vị trí
        raise NotImplementedError("Khoa cần cài đặt hàm _sift_down()")
