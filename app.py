import streamlit as st
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import plotly.graph_objects as go

# --- 網頁基礎設定 ---
st.set_page_config(
    page_title="互動式線性迴歸分析",
    page_icon="📈",
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- 1. 商業理解 (Business Understanding) ---
st.title("📈 互動式線性迴歸模擬器")
st.write("""
歡迎使用這個互動式模擬器！本工具旨在透過視覺化的方式，幫助您理解簡單線性迴歸的核心概念。
整個專案遵循 **CRISP-DM** 流程開發，您可以透過左側的控制面板來調整資料特性，並即時觀察模型的反應。
""")

# --- 使用者輸入介面 (UI in Sidebar) ---
st.sidebar.header("🛠️ 資料生成參數")
st.sidebar.write("請調整以下參數，觀察模型的變化：")

# 允許使用者修改參數
n_points = st.sidebar.slider(
    label="1. 資料點數量 (Number of Points)",
    min_value=50,
    max_value=1000,
    value=250,
    step=50,
    help="資料點越多，模型通常越穩定。"
)
slope_a = st.sidebar.slider(
    label="2. 真實斜率 a (True Slope)",
    min_value=-10.0,
    max_value=10.0,
    value=2.5,
    step=0.1
)
noise_level = st.sidebar.slider(
    label="3. 雜訊強度 (Noise Level)",
    min_value=0.0,
    max_value=100.0,
    value=20.0,
    step=1.0,
    help="雜訊代表資料中的隨機干擾，強度越高，資料點越分散。"
)
# 固定截距 b，以簡化問題
intercept_b = 5.0

# --- 2. 資料理解 & 3. 資料準備 (Data Understanding & Preparation) ---
@st.cache_data # 使用快取來加速重複計算
def generate_data(n, a, b, noise):
    """根據使用者輸入的參數生成資料"""
    X = np.random.rand(n, 1) * 100
    epsilon = np.random.randn(n, 1) * noise
    y = a * X + b + epsilon
    return X, y

# 生成資料
X, y = generate_data(n_points, slope_a, intercept_b, noise_level)

# --- 4. 模型建立 (Modeling) ---
# 初始化並訓練模型
model = LinearRegression()
model.fit(X, y)

# 取得模型預測結果
y_pred = model.predict(X)

# 取得模型學習到的係數
learned_a = model.coef_[0][0]
learned_b = model.intercept_[0]

# --- 5. 模型評估 (Evaluation) ---
mse = mean_squared_error(y, y_pred)
r2 = r2_score(y, y_pred)

st.header("📊 模型評估指標")
st.write("這裡是模型訓練後的表現。比較「真實值」與「學習值」，看看模型學得如何！")

col1, col2 = st.columns(2)
with col1:
    st.subheader("模型係數")
    # 使用 st.metric 來美化指標呈現
    c1, c2 = st.columns(2)
    c1.metric(label="真實斜率 (a)", value=f"{slope_a:.2f}")
    c2.metric(label="模型學習到的斜率", value=f"{learned_a:.2f}", delta=f"{learned_a - slope_a:.2f}")
    c1.metric(label="真實截距 (b)", value=f"{intercept_b:.2f}")
    c2.metric(label="模型學習到的截距", value=f"{learned_b:.2f}", delta=f"{learned_b - intercept_b:.2f}")

with col2:
    st.subheader("擁合優度")
    c1, c2 = st.columns(2)
    c1.metric(label="R-squared (R²)", value=f"{r2:.3f}", help="越接近1，代表模型解釋力越強。")
    c2.metric(label="均方誤差 (MSE)", value=f"{mse:.2f}", help="誤差越小越好。")


# --- 6. 部署 (Deployment - Visualization) ---
st.header("🖼️ 視覺化分析")
st.write("下圖展示了原始資料分佈、真實的線性關係，以及我們的模型所擬合出的結果。")

# 建立互動式圖表
fig = go.Figure()

# 繪製真實的線 (Ground Truth)
x_range = np.array([0, 100])
y_true_range = slope_a * x_range + intercept_b
fig.add_trace(go.Scatter(
    x=x_range,
    y=y_true_range,
    mode='lines',
    name='真實的線 (y = ax + b)',
    line=dict(color='limegreen', width=4, dash='dash')
))

# 繪製模型擬合的線 (Model Fit)
y_pred_range = model.predict(x_range.reshape(-1, 1))
fig.add_trace(go.Scatter(
    x=x_range,
    y=y_pred_range.flatten(),
    mode='lines',
    name='模型擬合線 (Model Prediction)',
    line=dict(color='red', width=4)
))

# 繪製原始資料點 (Raw Data)
fig.add_trace(go.Scatter(
    x=X.flatten(),
    y=y.flatten(),
    mode='markers',
    name='原始資料點',
    marker=dict(color='rgba(100, 100, 180, .7)', size=8, opacity=0.7)
))

# 更新圖表版面配置
fig.update_layout(
    title="線性迴歸擬合結果比較",
    xaxis_title="自變數 (X)",
    yaxis_title="應變數 (y)",
    legend=dict(yanchor="top", y=0.95, xanchor="left", x=0.01),
    height=500
)

st.plotly_chart(fig, use_container_width=True)

st.sidebar.info("本應用程式由 GitHub Copilot 生成。")