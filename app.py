import streamlit as st

st.title("⚡ حاسبة تكلفة الكهرباء")

kwh = st.number_input("الاستهلاك الشهري (kWh)", min_value=0.0, value=200.0)
price = st.number_input("سعر الكيلوواط (دج)", min_value=0.0, value=4.0)
tax = st.slider("الضريبة %", 0, 30, 9)

if st.button("احسب"):
    cost = kwh * price * (1 + tax / 100)
    st.success(f"التكلفة التقريبية: {cost:.2f} دج")
