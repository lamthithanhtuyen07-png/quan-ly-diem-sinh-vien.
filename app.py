
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. TẠO DỮ LIỆU
data = {
    "Họ và tên": [
        "Nguyễn Hoàng An", "Trần Minh Bình", "Lê Ngọc Chi", "Phạm Quốc Dũng", "Võ Thanh Hà",
        "Nguyễn Thùy Lan", "Trần Đức Minh", "Lê Hoàng Nam", "Phạm Minh Phúc", "Võ Khánh Trang"
    ],

    "Chuyên cần": [9, 8, 10, 7, 8, 6, 9, 7, 8, 10],

    "Giữa kỳ": [8, 7, 9, 8, 7, 6, 8, 9, 7, 9],

    "Cuối kỳ": [9, 8, 8, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 3. TÍNH ĐIỂM TỔNG KẾT
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

# 4. XẾP LOẠI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 5. HIỂN THỊ BẢNG ĐIỂM
st.subheader("Bảng điểm sinh viên")

st.dataframe(
    df.rename(columns={
        "Họ và tên": "Họ tên",
        "Chuyên cần": "Chuyên cần",
        "Giữa kỳ": "Giữa kỳ",
        "Cuối kỳ": "Cuối kỳ",
        "Tổng kết": "Tổng kết",
        "Xếp loại": "Xếp loại"
    }),
    use_container_width=True,
    hide_index=True
)

# 6. THỐNG KÊ
st.subheader("Thống kê kết quả học tập")

diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Số sinh viên đạt", so_sv_dat)
col3.metric("Điểm cao nhất", sv_cao_nhat["Tổng kết"])
col4.metric("Điểm thấp nhất", sv_thap_nhat["Tổng kết"])

st.write("Sinh viên cao nhất:", sv_cao_nhat["Họ và tên"])
st.write("Sinh viên thấp nhất:", sv_thap_nhat["Họ và tên"])

# 7. CHỌN SINH VIÊN
st.subheader("Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"]
)

sv = df[df["Họ và tên"] == ten_sv].iloc[0]

st.write("Họ và tên:", sv["Họ và tên"])
st.write("Điểm chuyên cần:", sv["Chuyên cần"])
st.write("Điểm giữa kỳ:", sv["Giữa kỳ"])
st.write("Điểm cuối kỳ:", sv["Cuối kỳ"])
st.write("Điểm tổng kết:", round(sv["Tổng kết"], 2))
st.write("Xếp loại:", sv["Xếp loại"])

# 8. BIỂU ĐỒ
fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(df["Họ và tên"], df["Tổng kết"])

ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")

ax.set_ylim(0, 10)

# Xoay tên sinh viên 45 độ
plt.xticks(rotation=45, ha="right")

# Tự động căn chỉnh biểu đồ
plt.tight_layout()

st.pyplot(fig)

# 9. THÔNG TIN NGƯỜI TẠO
st.divider()

st.caption("Người thực hiện: Lâm Thị Thanh Tuyền - 051308013090")
