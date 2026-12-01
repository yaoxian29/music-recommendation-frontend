import streamlit as st
import random

# 預設的推薦資料
mock_recommendations = {
    "中文歌曲": [
        "爛泥 - 草東沒有派對",
        "愛情的大特區 - 秀秀集團",
        "我還年輕 我還年輕 - 老王樂隊",
        "情歌你比我想得偉大 - 茄子蛋",
        "小幸運 - 田馥甄",
    ],
    "英文歌曲": [
        "Shape of You - Ed Sheeran",
        "Anti-Hero - Taylor Swift",
        "Let Her Go - Passenger",
        "Someone You Loved - Lewis Capaldi",
        "Stay With Me - Sam Smith",
    ],
    "日韓歌曲": [
        "Lemon - 米津玄師",
        "夜に駆ける - YOASOBI",
        "Dynamite - BTS",
        "Love Poem - IU",
        "きらり (Kirari) - 藤井風",
    ],
    "古典樂": [
        "月光奏鳴曲 - 貝多芬",
        "D 大調卡農 - 帕海貝爾",
        "四季 - 韋瓦第",
        "土耳其進行曲 - 莫札特",
        "天鵝湖 - 柴可夫斯基",
    ],
}

st.title("🎵 簡易音樂推薦系統")

# 讓使用者選擇音樂類型
music_type = st.selectbox(
    "請選擇音樂類型：", list(mock_recommendations.keys())
)
st.write(f"您目前選擇的類型是：**{music_type}**")

# 增加一個按鈕來執行推薦
if st.button("點擊我執行推薦！"):
    st.markdown(f"🎁 為您推薦精選 **{music_type}** 類型的好聽歌曲：")

    # 模擬隨機推薦
    recommended = random.sample(mock_recommendations[music_type], k=3)

    # 用 columns 做簡單的排版
    cols = st.columns(3)
    for i, song in enumerate(recommended):
        with cols[i]:
            st.success(song)