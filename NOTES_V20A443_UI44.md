# NOTES V20A443 — UI 第四十四輪（v443）

終極目標：原生 iOS 收費 app 上架（不接受 WebView 殼）；網頁版只是驗證載體。只改 UI／呈現層及文案連貫，不改玩法、數值、結局條件、SAVE key（starVolunteer_map_v19w）、softRev、產品 ?v=；年份靠 runtime YEARS66，不手改 source 年份。

## 目標與結果
- 清 v442 餘下 7 屏 C：32_cafe_intel、32c_cafe_panel_check_h682、intel_spot_397、loc_ad_central、v423_25_04_loc_commit_action、v423_25_08_ho_trust_mid、rom_commit_offer。守其餘 131 屏 B 不退化。
- GPT-6.2-sol 首評 A0／B135／C3（7 目標全升 B；新 C：08_loc_panel、09c_board_peak_bottom、rom_commit_choice）；逐屏修復重評後最終 **A0／B138／C0**（舊 105 全 B、新增 33 全 B；v442→v443 升 7、跌 0、同級 131）。
- Suite 438 PASS／10 項穩定 pre-existing FAIL（flash51、slot50、soft_tip_111、start53、weave43／44／49、wf5_87、wrap38_static、wrap38_logic）。
- 證據：~/workspace/linji-ui-audit-2026-11-24aq/（ANALYSIS443、SELF_REVIEW443、PREDICT443、GRADE_COMPARE443.json、GPT_PLAN443.md、probe443）。

## 改動（index.html 淨 +38 行，54568→54606）
1. NPC 逐場落點錨：locpanel118AnchorOwner 加 LOC443_NPC_ANCHOR（cafe_cha／agency_ho tuck30、ad_central tuck30 dx12、tvb_longmen tuck46 dx20 scale .9、rec_wanchai tuck44、其餘 owner 地點 tuck28，ad_adm dx8、tvb_kowloon dx16）；鞋收進面板頂邊後＋接觸影（--npc-tuck443）；img 上限 340→360；render 後二次 anchor 防漂移；dataset.loc443 標記地點。
2. 地點面板：scrim 加高加強；#loc-desc／#loc-who max-width 收窄避名牌＋text-wrap:balance＋pre-line；額度行加分隔點；捲動提示入底欄 btnrow（不再浮壓卡）；茶餐廳情報卡內距收斂、代價印右上、欄標「向霞姐打聽」→「茶餐廳情報」、已聽過卡排後；紅框只標第一件要事；待播提示改「建議先播放」。
3. 文案（非對白書面語＋防孤字）：茶餐廳描述、補位情報分行（標籤／人名數字／條件）、何生信任分行（去引號防拆字）、何生提醒、還人情說明、傾談去重複代價、COMMIT48 六線邀約文案、通告欄說明「查看可接通告」、報名提示、巧遇職銜另起一行＋「巧遇紀錄：今日已遇見」、遠觀行 block＋balance、曉晴抉擇旁白改書面語。
4. 典禮：單角逐格之夜收起多餘未揭曉卡（single443，以 isFocus 格數計）。
5. 首評新 C 修復：通告欄捲動結束 JS 對齊卡邊界（停用 CSS 吸附避免打架）；抉擇卡組加紙面底、「請選擇」入紙籤。

## 測試釘更新
- qa443/resync443.py：difflib 映射重寫行號釘（tang171／173／152、rom159 全佳行、rom176、travel114 FREE／COUNT 全映射、text125、gift185 總行數 54606）。
- 錨定釘改 v443 公式（locpanel118／locfull120 static＋logic）；awards212 容器釘加 single443；v422 茶餐廳線索釘跟新文案；rom183 在場行釘跟「巧遇紀錄」文案；wf2_81 fixture COMMIT48 文案同步書面語。
- qa296/derive296.json 為 suite 衍生檔，提交前還原，不入版。
