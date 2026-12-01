import os
from dotenv import load_dotenv
import requests
import streamlit as st

# 載入 .env 檔案中的環境變數
load_dotenv()
FASTAPI_URL = os.getenv("FASTAPI_URL")

st.set_page_config(page_title="音樂推薦系統", layout="wide")
st.title("🎵 音樂推薦系統")

# 建立兩個主要分頁
tab1, tab2 = st.tabs(["探索所有歌曲", "推薦與歌曲清單"])

# 設計「探索所有歌曲」分頁 (tab1)
with tab1:
    st.subheader("🔍 探索所有歌曲")
    st.write("請輸入您想查詢的歌曲範圍：")

    # 讓用戶輸入 skip 數量（預設為 0，最小為 0）
    skip_input = st.number_input(
        "從第幾首開始 (Skip)：",
        min_value=0,
        value=0,
        step=1,
        help="輸入要跳過的歌曲數量，從 0 開始",
    )

    # 讓用戶輸入 limit 數量（預設為 10，最小為 1）
    limit_input = st.number_input(
        "顯示多少首歌曲 (Limit)：",
        min_value=1,
        value=10,
        step=1,
        help="輸入要顯示的歌曲數量，至少為 1",
    )

    # 修改按鈕文本以反映動態查詢
    if st.button(f"取得歌曲 (跳過 {skip_input} 首，顯示 {limit_input} 首)"):
        try:
            # 向 /songs 端點發送請求，並使用用戶輸入的 skip 和 limit
            songs_response = requests.get(
                f"{FASTAPI_URL}/songs",
                params={"skip": skip_input, "limit": limit_input},
            )
            if songs_response.status_code == 200:
                data = songs_response.json()
                
                if data:  # 檢查是否有歌曲資料（縮排在內確保有取得 data）
                    st.write(
                        f"以下是從第 **{skip_input}** 首開始，共 **{limit_input}** 首歌曲："
                    )

                    # 建立 5 個並排的欄位，用於網格佈局，展現歌曲卡片
                    cols = st.columns(5)
                    for idx, item in enumerate(data):
                        song = item["song"]
                        artist_name = item["artist_name"]
                        col = cols[idx % 5]

                        with col:  # 在當前迴圈到達的欄位中放置歌唱卡片
                            # 使用 st.markdown() 和 HTML/CSS 創建歌唱卡片
                            st.markdown(
                                f"""
                                <div style="border: 1px solid #ddd; padding: 16px; border-radius: 12px; margin-bottom: 12px; background-color: #f9f9f9; height: 220px; display: flex; flex-direction: column; justify-content: space-between; box-shadow: 2px 2px 5px rgba(0,0,0,0.1);">
                                    <h4 style="margin-bottom: 4px; font-size: 18px; color: #333;">🎵 {song['song_title']}</h4>
                                    <p style="margin: 0; font-size: 14px; color: #555;"><b>藝人：{artist_name}</b></p>
                                    <p style="margin: 0; font-size: 12px; color: #777;">歌曲 ID：{song['song_id']}</p>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )
                else:
                    st.info("系統目前沒有歌曲資料，或您輸入的範圍無結果。")
            else:
                st.error("連線到後端 API 失敗，請檢查伺服器狀態。")
        except Exception as e:
            st.error(f"發生錯誤：{e}")

with tab2:
    st.header("🎯 使用者推薦與歌曲瀏覽")
    user_ids = []

    try:
        # 嘗試從 FastAPI 後端獲取前 10 位使用者 ID，作為下拉選單的選項
        user_list_resp = requests.get(f"{FASTAPI_URL}/users/")
        if user_list_resp.status_code == 200:
            user_ids = user_list_resp.json()[:10]
        else:
            st.warning(f"⚠️ 無法取得使用者列表，推薦功能可能受限。HTTP 狀態碼：{user_list_resp.status_code}")
    except requests.exceptions.ConnectionError:
        st.error("❌ 無法連線到後端伺服器，請檢查網路或 FastAPI 狀態。")
    except Exception as e:
        st.error(f"❌ 取得使用者 ID 時發生錯誤：{e}")

    # 讓使用者從下拉選單中選擇一位使用者
    selected_user = st.selectbox("請選擇一位使用者來獲取推薦：", user_ids if user_ids else ["無可用使用者"])

    # 點擊按鈕且確實有使用者被選擇時才執行推薦請求
    if st.button("取得推薦歌曲") and selected_user and selected_user != "無可用使用者":
        try:
            # 向 FastAPI 後端的特定使用者推薦端點發送請求
            rec_response = requests.get(f"{FASTAPI_URL}/users/{selected_user}/recommendations")
            if rec_response.status_code == 200:
                data = rec_response.json()

                if data:  # 檢查是否有推薦歌曲
                    st.write(f"以下是為使用者 **{selected_user}** 推薦的歌曲：")

                    cols = st.columns(5)  # 建立 5 個並排的欄位
                    # 迴圈歷程推薦歌曲並格式化展示
                    for idx, item in enumerate(data):
                        song = item["song"]
                        artist_name = item["artist_name"]
                        col = cols[idx % 5]

                        with col:  # 在當前迴圈到達的欄位中放置歌曲卡片
                            st.markdown(
                                f"""
                                <div style="border: 1px solid #ddd; padding: 16px; border-radius: 12px; margin-bottom: 12px; background-color: #f9f9f9; height: 200px; display: flex; flex-direction: column; justify-content: space-between; box-shadow: 2px 2px 5px rgba(0,0,0,0.1);">
                                    <h4 style="margin-bottom: 4px; font-size: 20px; color: #333;">🎵 {song['song_title']}</h4>
                                    <p style="margin: 0; font-size: 16px; color: #555;"><b>藝人：{artist_name}</b></p>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )
                else:
                    st.info(f"目前沒有為使用者 `{selected_user}` 找到推薦歌曲。")
            else:
                st.error(f"無法取得推薦資料，伺服器回應狀態碼：{rec_response.status_code}")
        except Exception as e:  # <--- 就是這裡少了一個對應的 except 捕捉例外
            st.error(f"發生錯誤：{e}")