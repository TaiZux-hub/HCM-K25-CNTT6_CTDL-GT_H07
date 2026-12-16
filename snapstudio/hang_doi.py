"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng cặp đôi chờ chụp của studio SnapStudio.

Cặp đôi đến trước được chụp trước. Mỗi phần tử trong hàng là mã đơn chụp (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (cặp đôi sắp được chụp)
        self.tail = None    # node cuối hàng (cặp đôi vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        new_node = Node(value)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
       

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        gia_tri = self.peek()
        self.head = self.head.next
        if self.head == None:
            self.tail = None
        self._size -= 1
        return gia_tri

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Cặp đôi có mã đơn chụp value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        urrent = self.head
        previous = None
        # Tìm node đầu tiên có giá trị cần xóa
        while current is not None:
            if current.value == value:
                # Trường hợp xóa node đầu
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                # Trường hợp xóa node cuối
                if current == self.tail:
                    self.tail = previous
                # Cập nhật số lượng
                self._size -= 1
                return True
            previous = current
            current = current.next
        # Không tìm thấy giá trị
        return False

