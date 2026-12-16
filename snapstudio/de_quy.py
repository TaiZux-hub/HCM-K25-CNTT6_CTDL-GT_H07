"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_anh(ds_anh):
    """Tổng số ảnh trong list ds_anh, tính bằng đệ quy.
    Ví dụ: tong_anh([40, 25, 60]) trả 125; tong_anh([]) trả 0."""
    # HOAN_THIEN
    pass


def la_doi_xung(ma):
    """Mã quà tặng đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("SNS") trả True; la_doi_xung("SN") trả False."""
    # SUA_LOI
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
