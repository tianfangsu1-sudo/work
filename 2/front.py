import streamlit as st
import requests
from PIL import Image
import io

# Flask OCR 接口地址
API_URL = "http://127.0.0.1:5000/ocr"

st.set_page_config(page_title="取件码识别", page_icon="📦", layout="centered")

st.title("📦 取件码 OCR 识别")
st.write("上传快递截图，系统会自动识别取件码。")

# 上传图片
uploaded_file = st.file_uploader("请选择一张图片", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # 显示上传的图片
    image = Image.open(uploaded_file)
    st.image(image, caption="上传的图片", use_column_width=True)

    # 调用 Flask 接口
    with st.spinner("正在识别，请稍候..."):
        files = {"file": uploaded_file.getvalue()}
        try:
            response = requests.post(API_URL, files={"file": uploaded_file.getvalue()})
            if response.status_code == 200:
                data = response.json()
                codes = data.get("codes", [])
                if codes:
                    st.success("✅ 识别成功！")
                    st.write("识别到的候选取件码：")
                    for c in codes:
                        st.code(c, language="text")
                else:
                    st.warning("⚠️ 未识别到取件码")
            else:
                st.error(f"请求失败: {response.status_code}")
        except Exception as e:
            st.error(f"调用接口出错: {e}")
