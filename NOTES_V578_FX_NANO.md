# v578 全套8條fx升級高清pixel風（2026-12-22，用戶批准）

- Nano Banana 3 每條一張12幀sprite sheet（4x3）一次生成切幀，12幀試點（試鏡）驗證流暢度同一致性後全套採用，唔用8幀。
- 8條：fx_shoot、fx_shoot_ext、fx_record、fx_audition、fx_train_a/b/c、fx_rest。參考只用自家fx場景描述，無外部參考。
- 規格同現行一致：960x540、24fps、3.0秒72幀（12幀每幀hold 6幀）、H.264 crf26，每條約226-293KB（舊約32-48KB）。
- Proofread：逐條場面/角色/配角面孔多樣/偽字查過；休息重出一版減霓虹偽字（月曆「吉」正確，霓虹為抽象形狀）。整套畫風一致：高清pixel、人物約半屏高、表情可讀。
- 顯示位路徑不變，fx cache-buster 統一升 ?v=20a578（同長度，headroom不變）；fx129/130/139/264 測試 pin resync 新 byte/sha，fx264 舊片像素檢查退役。
