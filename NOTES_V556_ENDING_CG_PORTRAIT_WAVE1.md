# v556 結局CG直向全屏第一波（E1/E0/E2/E3/E4/E6）

用戶 2026-12-21 批准 17 格逐波改直向全屏，今波 6 格，唔自動開第二波。

## 圖
- Nano Banana 3（gemini-nano-banana-3，經 88api2 chat completions＋modalities image/text）9:16 重新構圖，唔裁橫圖；入 repo 900×1600 webp（原出 1530×2720，E2 重出 900×1600）。
- 規格：人物大主體、面喺上半；底部約 28% 預留疊字（暗色簡單前景，冇面冇關鍵動作）；無字無偽字；平塗賽璐璐貼立繪，錨只定面／髮型，衫跟身份；1990–92 香港；群眾面孔年齡髮型面型衫款各異（prompt 明寫）。
- Proofread：E1 頒獎台舉獎座、E0 散場截紅的、E2 茶餐廳老闆戲服飲茶後生請教、E3 導演椅耳機、E4 鏡中華麗偶像對比真人疲倦一眼分明、E6 同阿媽家常飯電視播頒獎禮。E0 首出招牌疑似偽字、E2 首出枱面紙有字行，兩張加強 prompt 重出後合格。保留弱點：畫風帶輕微柔和陰影（非純兩階平塗）、E1 獎座係人形獎座造型。

## 顯示
- 結局事業場景頁全屏：modal 滿高滿框、figure fixed 貼 mask 全屏、稱號（rec.title，缺則格名）同結局文疊圖底漸變層白字、掣列透明漸變底；文字長可捲（#modal-inner 照舊捲動），判定同文案唔改。
- 直圖 6 格 object-fit:cover、object-position center 18%（唔裁面）。
- 兼容其餘 11 格橫圖（SS/FK/TK/SK/GH/CK/AK/ID/CR/E5/E7）：contain 全圖唔裁面置上半＋同圖 cover 模糊壓暗延伸底，文字照疊底漸變；逐波重出直圖後自動轉 cover（cgP556 名單加格）。
- 唔改 SAVE key、softRev、產品 ?v=。
