"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục snapstudio: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_cap_doi_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("A001")
    q.enqueue("A002")
    q.enqueue("A003")

    #Xoa cap doi cuoi hang
    assert q.roi_hang("A003") is True

    #Them cap doi moi
    q.enqueue("A004")

    #Kiem tra thu tu va tail
    assert q.to_list() == ["A001", "A002", "A004"]
    assert q.tail.value == "A004"


def test_roi_cap_doi_dau_hang():
    q = LinkedQueue()

    q.enqueue("A001")
    q.enqueue("A002")

    #xoa cap doi dau hang
    ket_qua = q.roi_hang("A001")

    #kiem tra ket qua xoa
    assert ket_qua is True

    #Kiem tra cap doi tiep theo duoc lay ra
    assert q.dequeue() == "A002"

    #kiem tra hang da rong
    assert q.is_empty() is True
    assert q.size() == 0