MUC_PHAT = 8000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]
def _tim_thiet_bi(ma_tb):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            return tb
    return None

def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    tb = _tim_thiet_bi(ma_tb)
    if tb is None or tb["nguoi_muon"] is not None:
        return False
    tb["nguoi_muon"] = ma_sv
    tb["so_ngay"] = so_ngay
    return True

def xem_dang_muon():
    pass


def tra_thiet_bi(ma_tb, so_ngay_giu):
    pass


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")

