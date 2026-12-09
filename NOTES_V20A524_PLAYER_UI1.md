# v524 玩家次序 UI 第一波（第一日結構）

終極目標：收費原生 iOS app 上架；網頁版只是驗證載體。
基線：v522 `bf060833` ＋ v523 `77fd3ad6`（A/B/C/resync）暫定基線；v523 落地 main `70f64e2a`（內容 `a9bcc1db`＋空 commit retrigger）後，本分支已 rebase 上 `70f64e2a`（零衝突；v523 四個 commits 識別為已上游而 drop），commit hashes 見下（rebase 後重寫）。

## 施工（分支 v524）

- A `284ff238` 教學／開局：教學第三步真通告示範入卡（可報名＋未達標各一）、第一步唐樓房間、星河金圈名牌修復、文案對位實際流程（四步後何生來電）、B01 全屏唐樓舞台＋阿偉單人＋電話何生；正典現居深水埗唐樓、黃大仙係長大地方（JAN67 regex 同步）。
- B `5d4a6a9d` 何生／結算：信任只講下一里程碑（14/100 尚差 11 到日常情報）、未解鎖行動渲染層收起、成本只標例外、結算雙軌固定帶＋92dvh、開發語言譯「行內印象」／過濾 raw key、何生 tuck 60。
- C `82c06f65` 巧遇／地點：女角巧遇 meet 閘（只認 meet 節點 done）、入地 offer 前移、女角入紅星共用全屏舞台＋貼底紙、缺圖四星暫停、9 句口語改書面語、全部地點負責人 tuck 60。
- D `392d905b` 通告欄：板頭兩行、通告紙直排卡、預計片酬大字＋工期＋機率＋門檻一行、折算移出卡面（詳情改名）、預設總片酬降序、取消置頂例外、紅印陳述最高總片酬、返回還原捲動位、門檻統一有效數值。
- 驗收 `1e07329e`：修 v401/v422 釘（結構／文案跟改，唔係豁免）、682 結算空白修復、待播提示／假巧遇紀錄／通告欄入口文案同源修正。

## 驗收

- 全新 profile、零播種、實際 touch：390×844 完整第一日（標題→教學→B01→何生→N1→結算→地圖→星河→通告欄／詳情／返回→手帳→reload 繼續）、430×932 關鍵屏、390×682 短屏。全部 exit 0、ERRORS []。
- 藍若曦 HE 真玩已證：零播種到 day 1089 結局，meet day 365、commit day 974、ending day 1065，事業 CR、感情 lan/commit、雙軌 485；全程藍巧遇 0 次，meet 閘對此線零影響。詳見 `~/workspace/linji-player-ui-v524-2026-12-09/romance_check/REPORT.md`（REPORT.md 內「藍若曦 HE 未證」一句已過時，以 romance_check 為準）。
- GPT-6.2-sol second opinion（`gpt_second524.md`）逐項裁決見 REPORT.md；唔報 A/B 做成功標準。
- Suite：`qa131/run_suite.sh` **TOTAL PASS 439 FAIL 11**，11 項全係 pre-existing 穩定 FAIL（slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43/44/49、wf5_87）。`qa296/derive296.json` 已還原。主檔 5,630,350 bytes（上限 5,726,915）。

## 樣本 vs 全域（C1–C7，對照 v522 全程報告 §4）

- 全域組件：C3 地點負責人 tuck 60（13 個列名地點）、C4 `add()` 成本只標例外＋通告欄。
- 只修樣本：C1 教學（只開局四步）、C2 幽靈背景（v499 無字化規則仍在，其他彈窗會重演）、C5 長紙（只劇情結算固定帶）、C6 佔位（只缺圖四星）、C7 事實層（逐項樣本修，無單一事實來源）。唔准將樣本講成全域完成。

## 未完／下一波

下一波優先波 1 信任與帳目急救（假警告、觀禮誤報、進度次序、日期差一日、結局事實、獎項名、季節／分類、帳目時序、debug 文字、c11／資產 404 盤點；施工單備於 `~/workspace/linji-player-ui-v525-prep-2026-12-09/SPEC.md`，未逐項核實）。
其餘：缺圖四位（沈映雪、江詩盈、胡美琳、韓秀婷，每位 fullbody 8 表情＋視線／身高表＋stand）、藍／葉雙層文案、地圖名牌命中區被茶餐廳 pin 覆蓋、08 冷氣旁白、選擇確認暗地圖／劇透重複、通告詳情浮頭／折算過度精確、手帳紙線／漸隱、廖炳星旁白口語、tuck fallback 地點盤點、細板排序定義待指明。

## 證據

- 報告：`~/workspace/linji-player-ui-v524-2026-12-09/REPORT.md`
- Suite：`~/workspace/linji-player-ui-v524-2026-12-09/suite524_final.txt`
- 截圖：`~/workspace/linji-player-ui-v524-2026-12-09/acceptance/shots390/`、`shots430/`、`shots682/`；施工 `after_A/`–`after_D/`
