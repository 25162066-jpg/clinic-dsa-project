"""
[ĐĂNG - YC TỰ CHỌN 2] Tự cài đặt Trie cho Gợi ý tự động (Autocomplete).
Hỗ trợ: tên thuốc, mã bệnh (ICD), tên bệnh nhân; không phân biệt hoa/thường & tiếng Việt không dấu.
"""
import unicodedata
from typing import List


def normalize_vietnamese(text: str) -> str:
    """Chuẩn hóa chuỗi tiếng Việt về chữ thường không dấu (VD: 'Nguyễn' -> 'nguyen')."""
    text = text.lower().strip()
    text = text.replace("đ", "d")
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.original_items: List[str] = []  # Lưu tên gốc có dấu để hiển thị


class AutocompleteTrie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, original_text: str) -> None:
        # TODO (Đăng): Chuẩn hóa bằng normalize_vietnamese và chèn vào Trie
        raise NotImplementedError("Đăng cần cài đặt hàm insert()")

    def remove(self, original_text: str) -> bool:
        # TODO (Đăng): Xóa mục khỏi Trie khi thuốc bị thu hồi / ngừng dùng
        raise NotImplementedError("Đăng cần cài đặt hàm remove()")

    def search_prefix(self, prefix: str, limit: int = 10) -> List[str]:
        # TODO (Đăng): Trả về tối đa `limit` gợi ý khớp phần đầu chuỗi
        raise NotImplementedError("Đăng cần cài đặt hàm search_prefix()")
