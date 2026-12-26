# -*- coding: utf-8 -*-
"""
Chuong trinh ho tro ra quyet dinh danh gia va xep hang 8 o trong yeu
trong mo hinh khoi chong chiu mang (Cyber Resilience Cube) bang phuong phap AHP.

Cach chay:
  python dss_cli.py ahp          # Tinh trong so AHP va kiem tra CR < 0.10
  python dss_cli.py ahp --loi    # Thu truong hop so sanh mau thuan (CR >= 0.10)
  python dss_cli.py xephang      # Xep hang 8 o tu muc uu tien cao den thap
  python dss_cli.py nhaptay      # Nhap truc tiep muc do uu tien giua cac tieu chi
"""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

TEP_DU_LIEU = Path(__file__).resolve().parent / "du_lieu.json"
HE_SO_RI_4 = 0.90


def tinh_ahp(ma_tran, tieu_chi, tieu_de=None):
    """Tinh trong so AHP, kiem tra ty so nhat quan CR va in ket qua khi can."""
    so_tc = len(ma_tran)
    tong_cot = [sum(ma_tran[i][j] for i in range(so_tc)) for j in range(so_tc)]

    # Chuan hoa theo tung cot va lay trung binh hang de ra trong so
    trong_so = []
    for i in range(so_tc):
        hang_chuan_hoa = [ma_tran[i][j] / tong_cot[j] for j in range(so_tc)]
        trong_so.append(sum(hang_chuan_hoa) / so_tc)

    # Tinh gia tri rieng lon nhat, chi so CI va ty so nhat quan CR
    tich_ma_tran = [sum(ma_tran[i][j] * trong_so[j] for j in range(so_tc)) for i in range(so_tc)]
    lambda_lon_nhat = sum(tich_ma_tran[i] / trong_so[i] for i in range(so_tc)) / so_tc
    chi_so_ci = (lambda_lon_nhat - so_tc) / (so_tc - 1)
    ty_so_cr = chi_so_ci / HE_SO_RI_4
    hop_le = ty_so_cr < 0.10

    if tieu_de:
        print(f"=== {tieu_de} ===")
        nhan_cot = [tc["ma"] for tc in tieu_chi]
        print("\nBảng so sánh mức độ quan trọng giữa 4 tiêu chí:")
        print("      " + " ".join(f"{nhan:>7}" for nhan in nhan_cot))
        for nhan, hang in zip(nhan_cot, ma_tran):
            print(f"  {nhan}  " + " ".join(f"{gia_tri:>7.3f}" for gia_tri in hang))

        print("\nTrọng số của từng tiêu chí:")
        for tc, w in zip(tieu_chi, trong_so):
            print(f"  {tc['ma']} - {tc['ten']:<28}: {w:.3f} ({w * 100:.1f}%)")

        print(f"\nKiểm tra độ nhất quán: Chỉ số nhất quán CI = {chi_so_ci:.4f} | Chỉ số ngẫu nhiên RI = {HE_SO_RI_4:.2f}")
        print(f"Tỷ số nhất quán CR = {ty_so_cr:.4f} | Kết luận: ", end="")
        if hop_le:
            print("HỢP LỆ (CR nhỏ hơn 0,10)")
        else:
            print("KHÔNG HỢP LỆ (CR từ 0,10 trở lên) - Cần điều chỉnh lại mức so sánh!")

    return {
        "trong_so": trong_so,
        "lambda_lon_nhat": lambda_lon_nhat,
        "ci": chi_so_ci,
        "ri": HE_SO_RI_4,
        "cr": ty_so_cr,
        "dat": hop_le,
    }


def xep_hang_va_in(danh_sach_o, trong_so):
    """Tinh tong diem co trong so cho tung o, phan tang, xep hang va in bang ket qua."""
    ket_qua = []
    for o in danh_sach_o:
        diem_uu_tien = sum(w * d for w, d in zip(trong_so, o["diem"]))
        diem_tb = sum(o["diem"]) / len(o["diem"])
        if diem_uu_tien >= 4.20:
            muc = "Ưu tiên cao (Xử lý ngay)"
        elif diem_uu_tien >= 3.60:
            muc = "Ưu tiên trung bình"
        else:
            muc = "Theo dõi"
        ket_qua.append({
            **o,
            "diem_uu_tien": round(diem_uu_tien, 3),
            "tb": round(diem_tb, 2),
            "muc": muc,
        })

    # Sap xep giam dan theo diem uu tien, neu trung thi xet tieu chi C1 roi ma o
    ket_qua.sort(key=lambda muc_o: (-muc_o["diem_uu_tien"], -muc_o["diem"][0], muc_o["ma"]))
    for thu_hang, o in enumerate(ket_qua, 1):
        o["hang"] = thu_hang

    print("\n" + "-" * 106)
    print(f"{'Hạng':<5} | {'Mã':<3} | {'Ô đánh giá trong mô hình':<37} | {'Điểm ưu tiên':>12} | {'TB đều':>6} | {'Mức ưu tiên'}")
    print("-" * 106)
    for o in ket_qua:
        print(f"#{o['hang']:<4} | {o['ma']:<3} | {o['ten']:<37} | {o['diem_uu_tien']:>12.3f} | {o['tb']:>6.2f} | {o['muc']}")
    print("-" * 106)
    print("\nĐề xuất xử lý trước (3 ô đang yếu và nguy hiểm nhất):")
    for o in ket_qua[:3]:
        print(f"  Hạng {o['hang']} [{o['ma']} - {o['ten']}] ({o['diem_uu_tien']:.3f} điểm): {o['goi_y']}")

    return ket_qua


def chay_chuong_trinh():
    """Doc tham so dong lenh va dieu phoi cac chuc nang ahp, xephang, nhaptay."""
    bo_phan_tich = argparse.ArgumentParser(
        description="Cong cu ho tro ra quyet dinh AHP va xep hang uu tien chong chiu mang"
    )
    nhom_lenh = bo_phan_tich.add_subparsers(dest="lenh", required=True)

    lenh_ahp = nhom_lenh.add_parser("ahp", help="Tinh trong so AHP va kiem tra do nhat quan")
    lenh_ahp.add_argument("--loi", action="store_true", help="Thu truong hop so sanh mau thuan")
    nhom_lenh.add_parser("xephang", help="Xep hang uu tien 8 o trong yeu")
    nhom_lenh.add_parser("nhaptay", help="Nhap truc tiep muc do quan trong giua cac tieu chi")

    tham_so = bo_phan_tich.parse_args()
    du_lieu = json.loads(TEP_DU_LIEU.read_text(encoding="utf-8"))
    tieu_chi = du_lieu["tieu_chi"]

    if tham_so.lenh == "ahp":
        ma_tran = du_lieu["ma_tran_ahp_loi"] if tham_so.loi else du_lieu["ma_tran_ahp"]
        tieu_de = "TÍNH TRỌNG SỐ AHP (TRƯỜNG HỢP SO SÁNH MÂU THUẪN)" if tham_so.loi else "TÍNH TRỌNG SỐ AHP (TRƯỜNG HỢP HỢP LỆ)"
        tinh_ahp(ma_tran, tieu_chi, tieu_de=tieu_de)
        return

    if tham_so.lenh == "xephang":
        ket_qua_ahp = tinh_ahp(du_lieu["ma_tran_ahp"], tieu_chi)
        if not ket_qua_ahp["dat"]:
            print("Cảnh báo: Bảng so sánh tiêu chí chưa nhất quán (CR >= 0,10), dừng xếp hạng.")
            return
        print(f"=== XẾP HẠNG ƯU TIÊN 8 Ô TRỌNG YẾU (Tỷ số nhất quán CR = {ket_qua_ahp['cr']:.4f} < 0,10) ===")
        xep_hang_va_in(du_lieu["giao_diem"], ket_qua_ahp["trong_so"])
        return

    if tham_so.lenh == "nhaptay":
        print("=== NHẬP TRỰC TIẾP MỨC ĐỘ QUAN TRỌNG GIỮA CÁC TIÊU CHÍ ===")
        print("Nhập số từ 1 đến 9 (hoặc phân số 1/2 đến 1/9). Bấm Enter để giữ mức mặc định.\n")

        danh_sach_cap = [(0, 1, "2"), (0, 2, "3"), (0, 3, "4"), (1, 2, "2"), (1, 3, "3"), (2, 3, "2")]
        ma_tran = [[1.0] * 4 for _ in range(4)]
        for i, j, mac_dinh in danh_sach_cap:
            while True:
                nhap = input(f"  {tieu_chi[i]['ten']} so với {tieu_chi[j]['ten']} [mặc định {mac_dinh}]: ").strip()
                chuoi = nhap if nhap else mac_dinh
                try:
                    gia_tri = float(Fraction(chuoi)) if "/" in chuoi else float(chuoi)
                    if not (1.0 / 9.0 - 1e-5 <= gia_tri <= 9.0 + 1e-5):
                        raise ValueError("Chỉ nhập trong khoảng từ 1/9 đến 9.")
                    ma_tran[i][j] = gia_tri
                    ma_tran[j][i] = 1.0 / gia_tri
                    break
                except Exception as loi:
                    print(f"    Thông báo: Giá trị chưa phù hợp ({loi}), vui lòng nhập lại.")

        ket_qua_ahp = tinh_ahp(ma_tran, tieu_chi, tieu_de="KẾT QUẢ TÍNH TRỌNG SỐ AHP (NHẬP TAY)")
        if ket_qua_ahp["dat"]:
            xep_hang_va_in(du_lieu["giao_diem"], ket_qua_ahp["trong_so"])


if __name__ == "__main__":
    chay_chuong_trinh()
