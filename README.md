# 互動式線性迴歸分析應用程式

## 專案簡介

這是一個基於 **CRISP-DM** 流程開發的互動式線性迴歸分析應用程式，使用 Streamlit 框架建構。透過這個應用程式，使用者可以：

- 調整線性方程式的斜率參數
- 控制資料點的雜訊強度
- 設定資料點的數量
- 即時觀察模型擬合結果
- 比較真實關係線與模型預測線

## CRISP-DM 流程實作

### 1. 商業理解 (Business Understanding)
- **目標**：建立教育工具，幫助使用者理解線性迴歸概念
- **成功指標**：提供直觀的視覺化介面和即時參數調整功能

### 2. 資料理解 (Data Understanding)
- 使用動態生成的資料，完全控制資料特性
- 基於線性方程式 `y = ax + b + noise` 生成資料點

### 3. 資料準備 (Data Preparation)
- 接收使用者參數輸入
- 使用 NumPy 生成符合需求的資料集
- 格式化資料以符合 scikit-learn 模型要求

### 4. 模型建立 (Modeling)
- 使用 `sklearn.linear_model.LinearRegression`
- 採用最小平方法進行線性擬合

### 5. 模型評估 (Evaluation)
- **量化指標**：R² 決定係數、均方誤差 (MSE)
- **視覺化評估**：原始資料點、真實關係線、模型擬合線對比

### 6. 部署 (Deployment)
- 使用 Streamlit 建立互動式網頁應用
- 提供側邊欄參數控制介面
- 整合 Plotly 互動式圖表

## 系統需求

- Python 3.7+
- 網頁瀏覽器

## 安裝說明

### 1. 安裝必要套件

```bash
pip install -r requirements.txt
```

或個別安裝：

```bash
pip install streamlit numpy pandas scikit-learn plotly
```

### 2. 執行應用程式

在專案目錄中執行：

```bash
streamlit run app.py
```

### 3. 開啟瀏覽器

執行後會自動開啟瀏覽器，或手動前往：
```
http://localhost:8501
```

## 功能說明

### 參數控制
- **資料點數量**：50-1000 個資料點，步進 50
- **真實斜率 a**：-10.0 到 10.0，步進 0.1
- **雜訊強度**：0.0 到 100.0，步進 1.0

### 評估指標
- **模型係數比較**：真實值 vs 學習值
- **擬合優度**：R² 決定係數和均方誤差

### 視覺化功能
- 原始資料點散佈圖
- 真實關係線（綠色虛線）
- 模型擬合線（紅色實線）
- 互動式圖表縮放和懸停資訊

## 檔案結構

```
nchu-11401-w2-hw-01/
├── app.py              # 主應用程式
├── requirements.txt    # 套件需求清單
├── README.md          # 專案說明文件
└── 1.md               # 原始作業要求與設計文件
```

## 技術特色

1. **響應式設計**：即時參數調整，立即反映結果
2. **視覺化豐富**：多層次資訊展示（資料點、真實線、擬合線）
3. **教育導向**：清晰的指標對比和說明文字
4. **快取機制**：使用 `@st.cache_data` 提升效能
5. **互動式圖表**：Plotly 提供縮放、懸停等功能

## 學習重點

透過這個應用程式，您可以觀察到：

1. **資料量影響**：增加資料點如何提升模型穩定性
2. **雜訊效應**：噪音如何影響模型擬合精度
3. **參數學習**：模型如何從資料中學習真實參數
4. **評估指標**：R² 和 MSE 如何反映模型表現

## 參考資源

- [CRISP-DM 方法論](https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_mining)
- [Streamlit 官方文件](https://docs.streamlit.io/)
- [scikit-learn 線性迴歸](https://scikit-learn.org/stable/modules/linear_model.html#ordinary-least-squares)
- [Plotly Python 圖表庫](https://plotly.com/python/)