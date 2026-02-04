import streamlit as st
import sqlite3

# إنشاء والاتصال بقاعدة البيانات
conn = sqlite3.connect('my_store.db')
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS products (name TEXT, price REAL)')
conn.commit()

st.title("📱 تطبيق إدارة المتجر")

# واجهة تسجيل البيانات
with st.form("data_form"):
    name = st.text_input("اسم المنتج")
    price = st.number_input("السعر", min_value=0.0)
    submitted = st.form_submit_button("حفظ البيانات")

    if submitted:
        c.execute('INSERT INTO products (name, price) VALUES (?,?)', (name, price))
        conn.commit()
        st.success("تم الحفظ بنجاح!")

# عرض البيانات المخزنة
if st.checkbox("عرض جميع المنتجات"):
    data = c.execute('SELECT * FROM products').fetchall()
    st.table(data)
