import pandas as pd
import plotly.express as px
import requests
import streamlit as st
import json

# 读取 Excel
df = pd.read_excel(r"D:\1new\work\3\company_data.xlsx")

# 假设地址列叫 "地址"
# 1. 去除空值
df = df[df["地址"].notna()]           # 去掉 NaN
df = df[df["地址"].str.strip() != ""] # 去掉空字符串

# 2. 截取前三个字符
df["地址前缀"] = df["地址"].str[:3]

# 3. 按照前三个字符聚合统计
result = df.groupby("地址前缀").size().reset_index(name="数量")

# 总条数
total = result["数量"].sum()
st.write("总条数：", total)

# 保存结果到 Excel
result.to_excel("地址前缀统计.xlsx", index=False)

# --- 地图绘制 ---
st.title("台湾公司地址统计 - 地图版")

url = "https://raw.githubusercontent.com/g0v/twgeojson/master/json/twCounty2010.geo.json"
geojson = requests.get(url).json()
# 读取台湾 geojson（需准备 taiwan.geojson）

with open("taiwan.geojson", "w", encoding="utf-8") as f:
    json.dump(geojson, f, ensure_ascii=False, indent=2)

fig = px.choropleth_mapbox(
    result,
    geojson=geojson,
    locations="地址前缀",
    color="数量",
    featureidkey="properties.name",  # geojson 文件里县市名称字段
    mapbox_style="carto-positron",
    zoom=6, center={"lat": 23.7, "lon": 121},
    opacity=0.6,
    color_continuous_scale="Reds"
)

st.plotly_chart(fig)
