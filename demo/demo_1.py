import streamlit as st

# 設定應用程式標題
st.title("我的音樂推薦系統")

# 輸出歡迎文字和說明
st.write("這是一個使用 Streamlit 建立的簡單網頁介面，請輕鬆探索音樂！")

# 直接輸出數值內容
recommendation_count = 12345
st.write("我們已經為您推薦了歌曲：", recommendation_count, "首！")