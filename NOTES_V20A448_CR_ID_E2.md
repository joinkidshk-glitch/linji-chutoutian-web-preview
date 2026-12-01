# v448 CR／ID／E2 結局門檻修復

用戶 2026-12-01 拍板照建議開票。派工 brief：`linji-cr-id-e2-repair-brief-2026-12-01.md`。基線 main v447 `73bc129a`（派工前對 live code 重新核實常數同判定次序，與 brief 一致）。

## 修法

1. **CR 改「信用明顯領先」＋排 SS 之前**：`credit−fame ≥ +30`（新常數 `crLeadMin: 30`，取代 `credit≥fame−10`），保留 credit≥55、fame≥35、dual≥150；判定移 SS 之前，取消 v432 次序下 CR 實際被 SS 封頂 300 嘅問題。
2. **E2 對齊中段帶**：credit≥42、fame≥35、credit≥fame−10，新增 `dual<300`（SS 線以下、領先未達 +30 嘅中段先係甘草王）。
3. **ID 不變**。

判定原則（用戶 2026-11-27）：派合資格中最好嘅結局，有具體身份先過 SS。CR 信用領先 +30 係具體實力身份，排 SS 之前合原則；領先太薄嘅高分局照落 SS。

## 判定層回測

- 覆驗七條路線 profile：CR 第一局 243/311（+68）→ CR；CR 第二局 205/223（+18）→ SS；E2 守門局 139/155（+16、dual 294）→ E2；ID 兩局 401/425（+24）、377/390（+13，負標籤 2、對照信用 274）→ ID；E3 兩變體排先不受影響。
- **normal→SS 核實結果（如實交代）**：v424 正常局 374/504（credit−fame +130）改落 CR——信用大幅領先屬具體實力身份，合「有具體身份先過 SS」；SS 仍可達（SS 指向局 276/305、+29 → SS）。
- 17 格覆核：專長格（E1／FK／TK／SK／GH／CK／AK）同 E3／E5／E4 判定位置不變、排 CR 之前，不受影響；受影響只有 SS／CR／E2／ID／E0 尾段，逐格錨點已更新（test_v432_logic 51 項、test_v393_logic 59 項、test_ladder95_logic 全過）。

## 真玩驗證（三條零播種路線，2026-12-01）

- **CR 命中**：fame 234／credit 296／dual 530／credit−fame **+62**／負標籤 0，day 1066 落 CR。對照 v432 覆驗局（243/311/+68 落 SS），形態相近而今正確落 CR。
- **E2 命中**：fame 113／credit 128／dual 241／credit−fame **+15**／負標籤 1，day 1094 落 E2（dual 距 SS 線差 59，margin <+30 冇被 CR 截）。
- **ID 命中**：fame 382／credit 407／dual 789／credit−fame **+25**／負標籤 2／對照信用 227，day 1066 落 ID。v432 同型局（+24）曾被 CR 截走，新門檻下直接落 ID。

三格各有一局零播種真玩直接落格，驗收齊。路線報告：`~/workspace/linji-v448-trueplay/{cr,e2,id}/ROUTE.md`。

## 測試

- Suite：437 PASS／11 FAIL 中 tang152 釘行漂移已修（直接覆驗 PASS），其餘 10 項為穩定 pre-existing FAIL（flash51、slot50、soft_tip_111、start53、weave43、weave44、weave49、wf5_87、wrap38_static、wrap38_logic），回到基線 438／10。
- index.html 淨 +1 行，行號釘 resync：gift185／tang171／tang173／tang152／rom159／rom176／text125／travel114。
