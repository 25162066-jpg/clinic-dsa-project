"""
[KHOA] Bộ điều phối trung tâm của tầng DSA Core.
Tầng Presentation chỉ gọi các hàm của ClinicEngine, không chạm trực tiếp vào cấu trúc dữ liệu.
"""
from core.hash_table import HashTable
from core.indexed_heap import IndexedBinaryHeap
from core.trie import AutocompleteTrie
from core.department_router import DepartmentRouter


class ClinicEngine:
    def __init__(self):
        self.patients = HashTable()                 # MC1 (Nhật)
        self.triage_queue = IndexedBinaryHeap()     # MC2 (Khoa) + YC1 (Đạt)
        self.autocomplete = AutocompleteTrie()      # YC2 (Đăng)
        self.router = DepartmentRouter()            # YC3 (Nghĩa)
