# DỰ ÁN: TẠO VÀ QUẢN LÝ DANH SÁCH VIỆC CẦN LÀM

from builtins import enumerate

import streamlit as st

# Tạo bộ nhớ lưu danh sách công việc
if "todo" not in st.session_state:
    st.session_state.todo = []

todo = st.session_state.todo


# THÊM VIỆC CẦN LÀM
def them_viec_can_lam():

    st.subheader("➕ Thêm công việc mới")

    viec = st.text_input("Nhập tên công việc")

    mo_ta = st.text_input("Nhập mô tả công việc")

    hoan_thanh = st.selectbox(
        "Nhập trạng thái hoàn thành",
        ["Không", "Có"]
    )

    if st.button("Thêm công việc"):

        cv = {
            "ten": viec,
            "mo_ta": mo_ta,
            "hoan_thanh": hoan_thanh
        }

        todo.append(cv)

        st.success(
            f"Đã thêm việc '{viec}' thành công!"
        )


# TÌM KIẾM VIỆC CẦN LÀM
def tim_kiem_viec_can_lam():

    st.subheader("🔍 Tìm kiếm công việc")

    ten_can_tim = st.text_input(
        "Nhập tên công việc cần tìm"
    )

    if ten_can_tim:

        tim_thay = False

        for cv in todo:

            if cv["ten"].lower() == ten_can_tim.lower():

                st.success("Tìm thấy công việc")

                st.write(
                    f"📌 {cv['ten']}"
                )

                st.write(
                    f"📝 {cv['mo_ta']}"
                )

                st.write(
                    f"✅ Hoàn thành: {cv['hoan_thanh']}"
                )

                tim_thay = True

        if not tim_thay:
            st.error(
                "Không tìm thấy công việc có tên này."
            )


# XÓA VIỆC CẦN LÀM
def xoa_viec_can_lam():

    st.subheader("🗑️ Xóa công việc")

    ten_can_xoa = st.text_input(
        "Nhập tên công việc cần xóa"
    )

    if st.button("Xóa công việc"):

        for cv in todo:

            if cv["ten"].lower() == ten_can_xoa.lower():

                todo.remove(cv)

                st.success(
                    f"Đã xóa việc '{ten_can_xoa}' thành công!"
                )

                st.rerun()

        st.error(
            "Không tìm thấy công việc có tên này."
        )


# HIỂN THỊ TẤT CẢ CÔNG VIỆC
def hien_thi_tat_ca_viec():

    st.subheader("📋 Danh sách công việc")

    if not todo:

        st.info(
            "Danh sách công việc đang trống."
        )

        return

    for i, cv in enumerate(todo, start=1):

        st.write(
            f"{i}. {cv['ten']}"
        )

        st.write(
            f"   Mô tả: {cv['mo_ta']}"
        )

        st.write(
            f"   Hoàn thành: {cv['hoan_thanh']}"
        )

        st.divider()


# MENU
def menu():

    st.title(
        "📝 QUẢN LÝ CÔNG VIỆC CẦN LÀM"
    )

    lua_chon = st.sidebar.radio(
        "Chọn chức năng",
        [
            "Thêm công việc mới",
            "Tìm kiếm theo tên công việc",
            "Hiển thị tất cả công việc",
            "Xóa công việc"
        ]
    )

    if lua_chon == "Thêm công việc mới":
        them_viec_can_lam()

    elif lua_chon == "Tìm kiếm theo tên công việc":
        tim_kiem_viec_can_lam()

    elif lua_chon == "Hiển thị tất cả công việc":
        hien_thi_tat_ca_viec()

    elif lua_chon == "Xóa công việc":
        xoa_viec_can_lam()


menu()