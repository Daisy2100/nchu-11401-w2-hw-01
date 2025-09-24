# 🚀 Streamlit Cloud 部署指南

## 部署步驟

### 1. 準備工作
- ✅ 程式碼已推送到 GitHub
- ✅ requirements.txt 已更新版本
- ✅ .streamlit/config.toml 設定檔已建立

### 2. 訪問 Streamlit Cloud
1. 前往 https://share.streamlit.io/
2. 使用 GitHub 帳戶登入

### 3. 部署應用程式
1. 點擊 "New app" 或 "Create an app"
2. 填入以下資訊：
   - **Repository**: `Daisy2100/nchu-11401-w2-hw-01`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL**: `nchu-linear-regression` (或您喜歡的名稱)

### 4. 高級設定 (可選)
在 "Advanced settings" 中可以設定：
- **Python version**: 3.9 (推薦)
- **Additional requirements**: (通常不需要)

### 5. 部署
點擊 "Deploy!" 按鈕，等待部署完成

## 🌐 預期部署 URL
部署完成後，您的應用程式將可在以下 URL 訪問：
```
https://nchu-linear-regression.streamlit.app/
```
或
```
https://[您設定的app-name].streamlit.app/
```

## 🛠️ 疑難排解

### 常見問題
1. **部署失敗**：檢查 requirements.txt 的套件版本
2. **載入緩慢**：第一次訪問可能需要較長時間
3. **應用程式睡眠**：免費版會在閒置後進入睡眠狀態

### 部署狀態檢查
- 🟢 **Running**: 應用程式正常運行
- 🟡 **Sleeping**: 閒置中，首次訪問需要喚醒
- 🔴 **Error**: 部署錯誤，需要檢查日誌

## 📊 部署後測試
部署成功後，請測試以下功能：
- [ ] 側邊欄滑桿是否正常運作
- [ ] 圖表是否正確顯示
- [ ] 參數調整後圖表是否即時更新
- [ ] 評估指標是否正確計算

## 🎯 專案亮點
- 🎓 **教育價值**: 直觀的線性迴歸學習工具
- 💻 **互動體驗**: 即時參數調整和視覺化
- 📈 **專業展示**: 符合 CRISP-DM 方法論
- 🎨 **美觀設計**: 現代化的使用者介面

---

## 📞 支援資源
- [Streamlit Cloud 官方文件](https://docs.streamlit.io/streamlit-cloud)
- [部署教學影片](https://www.youtube.com/watch?v=HKoOBiAaHGg)
- GitHub Repository: https://github.com/Daisy2100/nchu-11401-w2-hw-01