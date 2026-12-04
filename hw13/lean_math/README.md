# lean_math

這是一個使用 **Lean 4** 與 **Mathlib** 建立的形式化數學證明練習專案。

## 環境需求

- [elan](https://github.com/leanprover/elan)（Lean 4 工具鏈管理器，包含 `lean` 與 `lake`）
- [Visual Studio Code](https://code.visualstudio.com/)
- VS Code 擴充套件：**Lean 4** (`leanprover.lean4`)

## 快速開始

1. **下載專案或進入專案資料夾**
   ```bash
   cd lean_math
   ```

2. **下載 Mathlib 預編譯快取**
   為避免從頭編譯 Mathlib，請先執行以下指令取得 `.olean` 快取檔：
   ```bash
   lake exe cache get
   ```

3. **使用 VS Code 開啟專案**
   請務必將 `lean_math` 資料夾設為 VS Code 的根目錄（不要從上層資料夾開啟），以確保 Lean 伺服器能正確載入 Mathlib：
   ```bash
   code .
   ```

4. **開始驗證證明**
   開啟 `LeanMath/Basic.lean`，等待左下角狀態列載入完成後，即可透過右側的 **Lean Infoview** 即時檢視證明目標（Tactic state）。

## 專案結構

```text
lean_math/
├── LeanMath/
│   └── Basic.lean      # 主要的數學證明練習檔案
├── LeanMath.lean       # 模組進入點
├── lakefile.toml       # Lake 專案與 Mathlib 相依性設定檔
├── lean-toolchain      # 指定使用的 Lean 4 版本
└── README.md           # 專案說明文件
```

## 練習紀錄

- **`even_add_even`**（位於 `LeanMath/Basic.lean`）
  - 命題：對於任意整數 $a, b \in \mathbb{Z}$，若 $a$ 與 $b$ 皆為偶數，則 $a + b$ 亦為偶數。
  - 使用策略：`rcases`、`use`、`rw`、`ring`。

## 常用策略筆記

| 策略 (Tactic) | 用途說明 |
| :--- | :--- |
| `rcases` | 拆解已知條件（例如從存在性假設 `∃ k, ...` 中取出變數與性質） |
| `use` | 為存在性目標（`∃`）提供具體的見證者 |
| `rw` | 利用已知等式替換目標或假設中的表達式 |
| `ring` | 自動化證明加減乘法與多項式相關的代數等式 |
| `linarith` | 自動化處理線性等式與不等式的推導 |