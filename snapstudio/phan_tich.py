"""Mục 4.1: các hàm có sẵn của hệ thống studio SnapStudio. Không sửa file này.

Mỗi cặp đôi là một dict, ví dụ {"ma_don": "DC-305", "concept": "Cổ điển", "so_anh": 40}.
n là số cặp đôi trong danh sách.
"""


def tim_cap_doi(ds_cap_doi, ma_don):
    """Trả về chỉ số của cặp đôi có mã đơn chụp ma_don, không có thì trả None."""
    for i in range(len(ds_cap_doi)):
        if ds_cap_doi[i]["ma_don"] == ma_don:
            return i
    return None


def loc_trung(ds_cap_doi):
    """Trả về list mã đơn chụp, bỏ các mã đơn chụp bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for cap_doi in ds_cap_doi:
        if cap_doi["ma_don"] not in ket_qua:
            ket_qua.append(cap_doi["ma_don"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng cặp đôi ở đầu danh sách chờ vào phòng chụp cho đến khi hết cặp đôi."""
    da_goi = []
    while len(ds_cho) > 0:
        cap_doi = ds_cho.pop(0)
        da_goi.append(cap_doi["ma_don"])
    return da_goi
