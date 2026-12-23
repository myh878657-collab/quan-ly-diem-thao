import hmac
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

HO_TEN_SV = "NGUYEN LE PHUONG THAO "
MSSV = "082308008851"

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

TAI_KHOAN = {"admin": "123456"}
try:
    TAI_KHOAN = dict(st.secrets["users"])  
except Exception:
    pass

if "da_dang_nhap" not in st.session_state:
    st.session_state["da_dang_nhap"] = False

if not st.session_state["da_dang_nhap"]:
    st.subheader("Đăng nhập")
    with st.form("form_dang_nhap"):
        ten_dn = st.text_input("Tên đăng nhập")
        mat_khau = st.text_input("Mật khẩu", type="password")
        nut = st.form_submit_button("Đăng nhập")
    if nut:
        if ten_dn in TAI_KHOAN and hmac.compare_digest(str(TAI_KHOAN[ten_dn]), mat_khau):
            st.session_state["da_dang_nhap"] = True
            st.session_state["ten_dn"] = ten_dn
            st.rerun()
        else:
            st.error("Sai tên đăng nhập hoặc mật khẩu!")
    st.stop()   # chưa đăng nhập thì dừng, không hiện nội dung bên dưới

st.sidebar.write(f"Xin chào, **{st.session_state['ten_dn']}**")
if st.sidebar.button("Đăng xuất"):
    st.session_state["da_dang_nhap"] = False
    st.rerun()
# ====== HẾT PHẦN ĐĂNG NHẬP ======

data = {"Ho_ten": ["Nguyễn Hoài An", "Trần Văn Bình", "Đặng Cẩm Chi", "Đỗ Hoàng Dũng", "Nguyễn Hoàng Hà",
                   "Ngô Ngọc Lan", "Trần Duy Minh", "Đỗ Nhựt Nam", "Nguyễn Tấn Phúc", "Dương Thị Thu Trang"],
        "Chuyen_can": [9.0, 8.5, 7.5, 6.0, 9.5, 5.5, 8.0, 4.5, 7.0, 8.8],
        "Giua_ky":    [8.0, 7.5, 6.5, 5.5, 9.0, 5.0, 7.0, 4.0, 6.5, 8.2],
        "Cuoi_ky":    [8.5, 8.0, 7.0, 5.0, 9.2, 4.5, 7.5, 3.5, 6.0, 8.6]}

df = pd.DataFrame(data)

df["Tong_ket"] = (
    0.20 * df["Chuyen_can"]
    + 0.30 * df["Giua_ky"]
    + 0.50 * df["Cuoi_ky"]
).round(2)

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

diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5.0).sum()

ten_cot = {"Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần",
           "Giua_ky": "Giữa kỳ", "Cuoi_ky": "Cuối kỳ",
           "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"}

st.subheader("Bảng điểm")
st.dataframe(df.rename(columns=ten_cot), hide_index=True)

st.subheader("Thống kê")
c1, c2 = st.columns(2)
c1.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
c2.metric("Số sinh viên đạt", f"{so_sv_dat}/{len(df)}")
st.success(f"Cao nhất: {sv_cao_nhat['Ho_ten']} - {sv_cao_nhat['Tong_ket']}")
st.warning(f"Thấp nhất: {sv_thap_nhat['Ho_ten']} - {sv_thap_nhat['Tong_ket']}")

st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn một sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
cot = st.columns(5)
for o, k in zip(cot, ["Chuyen_can", "Giua_ky", "Cuoi_ky", "Tong_ket", "Xep_loai"]):
    o.metric(ten_cot[k], str(sv[k]))

st.subheader("Biểu đồ điểm tổng kết")
plt.figure(figsize=(10, 6))
plt.barh(df["Ho_ten"], df["Tong_ket"], color="skyblue", edgecolor="navy")
plt.gca().invert_yaxis()  
plt.title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN", fontsize=14, fontweight="bold")
plt.xlabel("Điểm tổng kết", fontsize=12)
plt.ylabel("Họ và tên sinh viên", fontsize=12)
plt.xlim(0, 10)

for index, value in enumerate(df["Tong_ket"]):
    plt.text(value + 0.1, index, str(value), va="center")

plt.tight_layout()
st.pyplot(plt.gcf())

st.divider()
st.caption(f"Người tạo: {HO_TEN_SV} - MSSV: {MSSV}")
