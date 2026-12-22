import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="SHOES SHOP",
    page_icon="👟"
)

#กำหนดราคารองเท้า
prices = {
    "Nike Air Force 1":3500,
    "Adidas Samba":3200,
    "Converse Chuck Taylor":1800
}

#แสดงหัวข้อเว็บไซต์
st.title("👟SHOES SHOP")
st.write("ระบบจำหน่ายรองเท้าออนไลน์")

st.divider()

#แสดงประเภทรองเท้า
st.subheader("ประเภทรองเท้า")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Nike Air Force 1")
  st.write("3500 บาท")

with col2:
  st.info("Adidas Samba")
  st.write("3200 บาท")

with col3:
  st.info("Converse Chuck Taylor")
  st.write("1800 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกชื่อรุ่นรองเท้า",
    ["Nike Air Force 1","Adidas Samba","Converse Chuck Taylor"]
)
quantity = st.number_input(
    "จำนวนรองเท้า",
    min_value =1,
    max_value =5,
    value =1
)

#คำนวณราคา
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อคู่: ",price,"บาท")
st.write("จำนวน: ",quantity,"คู่")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อรองเท้าเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("รุ่นรองเท้า:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อคู่:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("SHOES SHOP - รองเท้าราคาคุณภาพราคาคุ้มค่า")
