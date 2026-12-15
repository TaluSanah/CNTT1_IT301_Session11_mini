"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if isinstance(kwh, bool) or not isinstance(kwh, int):
        raise TypeError("kwh phải là số nguyên không âm")
    if kwh < 0:
        raise ValueError("kwh phải là số nguyên không âm")

    def tinh_theo_bac(con_lai, vi_tri):
        if con_lai == 0:
            return 0
        if vi_tri >= len(bang_gia):
            raise ValueError("Bảng giá không đủ bậc cho sản lượng")

        gioi_han, don_gia = bang_gia[vi_tri]
        if gioi_han is None:
            return con_lai * don_gia
        if gioi_han <= 0:
            raise ValueError("Giới hạn bậc giá phải lớn hơn 0")

        dung_trong_bac = min(con_lai, gioi_han)
        return dung_trong_bac * don_gia + tinh_theo_bac(
            con_lai - dung_trong_bac, vi_tri + 1
        )

    return tinh_theo_bac(kwh, 0)


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
