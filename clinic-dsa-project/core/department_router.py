"""
[NGHĨA - YC TỰ CHỌN 3] Phân luồng & Chuyển khoa bệnh nhân.
Mỗi chuyên khoa có một hàng chờ ưu tiên riêng (IndexedBinaryHeap).
"""
from typing import Optional
from core.hash_table import HashTable
from core.indexed_heap import IndexedBinaryHeap
from core.models import Visit


class DepartmentRouter:
    def __init__(self):
        # Ánh xạ department_id -> IndexedBinaryHeap của khoa đó
        self.departments = HashTable()
        # Ánh xạ visit_id -> department_id hiện tại để định vị nhanh khi chuyển khoa
        self.visit_to_dept = HashTable()

    def register_department(self, dept_id: str) -> None:
        if self.departments.get(dept_id) is None:
            self.departments.put(dept_id, IndexedBinaryHeap())

    def route_visit(self, visit: Visit) -> None:
        # TODO (Nghĩa): Đưa lượt khám vào hàng chờ của đúng chuyên khoa
        raise NotImplementedError("Nghĩa cần cài đặt hàm route_visit()")

    def transfer_visit(self, visit_id: str, target_dept_id: str) -> bool:
        # TODO (Nghĩa): Xóa lượt khám khỏi khoa cũ và đưa vào khoa đích
        raise NotImplementedError("Nghĩa cần cài đặt hàm transfer_visit()")

    def call_next_in_department(self, dept_id: str) -> Optional[Visit]:
        # TODO (Nghĩa): Gọi ca ưu tiên cao nhất trong một chuyên khoa cụ thể
        raise NotImplementedError("Nghĩa cần cài đặt hàm call_next_in_department()")
