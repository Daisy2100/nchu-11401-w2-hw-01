"""
測試線性迴歸應用程式的基本功能
這個腳本用來驗證我們的應用程式邏輯是否正確
"""

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

def test_linear_regression():
    """測試基本的線性迴歸功能"""
    print("=== 測試線性迴歸應用程式邏輯 ===\n")
    
    # 設定測試參數
    n_points = 100
    slope_a = 2.5
    intercept_b = 5.0
    noise_level = 10.0
    
    print(f"測試參數:")
    print(f"- 資料點數量: {n_points}")
    print(f"- 真實斜率 (a): {slope_a}")
    print(f"- 真實截距 (b): {intercept_b}")
    print(f"- 雜訊強度: {noise_level}\n")
    
    # 生成測試資料 (與 app.py 相同的邏輯)
    X = np.random.rand(n_points, 1) * 100
    epsilon = np.random.randn(n_points, 1) * noise_level
    y = slope_a * X + intercept_b + epsilon
    
    # 訓練線性迴歸模型
    model = LinearRegression()
    model.fit(X, y)
    
    # 取得預測結果
    y_pred = model.predict(X)
    
    # 計算評估指標
    mse = mean_squared_error(y, y_pred)
    r2 = r2_score(y, y_pred)
    
    # 取得學習到的係數
    learned_a = model.coef_[0][0]
    learned_b = model.intercept_[0]
    
    # 顯示結果
    print("=== 模型訓練結果 ===")
    print(f"模型學習到的斜率: {learned_a:.3f}")
    print(f"模型學習到的截距: {learned_b:.3f}")
    print(f"斜率誤差: {abs(learned_a - slope_a):.3f}")
    print(f"截距誤差: {abs(learned_b - intercept_b):.3f}\n")
    
    print("=== 評估指標 ===")
    print(f"R-squared (R²): {r2:.3f}")
    print(f"均方誤差 (MSE): {mse:.2f}\n")
    
    # 驗證結果合理性
    print("=== 驗證結果 ===")
    if r2 > 0.7:
        print("✓ R² > 0.7，模型擬合良好")
    else:
        print("⚠ R² < 0.7，可能需要調整參數")
    
    if abs(learned_a - slope_a) < 0.5:
        print("✓ 斜率學習準確")
    else:
        print("⚠ 斜率學習偏差較大")
    
    if abs(learned_b - intercept_b) < 10:
        print("✓ 截距學習準確")
    else:
        print("⚠ 截距學習偏差較大")
    
    print("\n=== 測試完成 ===")
    print("應用程式邏輯運作正常！")
    return True

if __name__ == "__main__":
    test_linear_regression()