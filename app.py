
  


import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

HO_TEN = "Nguyễn Lê Phương Thảo"
MSSV = "082308008851"

st.set_page_config(page_title="Quản lý điểm sinh viên")

du_lieu = {
    "Ho_ten": ["Nguyễn Văn An", "Trần Thị Bình", "Lê Văn Cường", "Phạm Thị Dung", "Hoàng Văn Em",
               "Vũ Thị Phương", "Nguyễn Minh Quân", "Đặng Thị Hồng", "Bùi Văn Khoa", "Lê Thị Lan"],
    "Chuyen_can": [8.5, 9.0, 7.0, 6.5, 8.0, 7.5, 9.5, 5.0, 8.0, 7.0],
    "Giua_ky": [7.5, 8.0, 6.0, 5.5, 7.0, 8.5, 9.0, 6.5, 7.5, 6.5],
    "Cuoi_ky": [8.0, 8.5, 6.5, 7.0, 7.5, 9.0, 8.5, 7.0, 8.0, 7.5],
}
df = pd.DataFrame(du_lieu)

df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)


def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

st.subheader("Bảng điểm")
bang = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(bang, hide_index=True)

st.subheader("Thống kê")
diem_trung_binh = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

st.write("Điểm trung bình của lớp:", round(diem_trung_binh, 2))
st.write("Sinh viên có điểm tổng kết cao nhất:", sv_cao_nhat["Ho_ten"], "-", sv_cao_nhat["Tong_ket"])
st.write("Sinh viên có điểm tổng kết thấp nhất:", sv_thap_nhat["Ho_ten"], "-", sv_thap_nhat["Tong_ket"])
st.write("Số sinh viên đạt:", so_sv_dat, "/", len(df))

st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên:", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(df["Ho_ten"], df["Tong_ket"], color="steelblue")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT 10 SINH VIÊN")
ax.set_xlabel("Họ và tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig)

st.caption("Người tạo: " + HO_TEN + " - MSSV: " + MSSV)
