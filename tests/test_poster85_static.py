# v528 H0：上限重訂——主檔已 5,822,367 字節（v527 劇情可信度波自然增長），離舊上限 5,826,915 只剩 4,548 字節 headroom；第五波「回報與高潮」預計新增約 13,000–23,000 字節，舊上限即刻唔夠用。重訂為 5,926,915（舊上限＋100,000，沿 v513／v525 機制）。上限原意係防主檔無節制脹大，唔係鎖死自然增長——但要講清楚：今次 +100,000 實際只夠 1–3 波，唔係 v513 當年講嘅「約 20 輪 headroom」（每波 13–23K，100K 頂多 4–7 波，保守計 1–3 波先穩陣）；下一波之前要再檢討上限或分拆主檔。詳見 NOTES_V20A528_H0.md。
# v583：用戶2026-12-24批准上限放寬，沿機制舊上限＋100,000 → 6,026,915；主檔 5,927,443，headroom 99,472。
# v525 C2：上限重訂——主檔已 5,730,704 字節（C2 週結算紙＋可行性系統＋書名號去重自然增長 +27,524），舊上限 5,726,915 已無 headroom，重訂為 5,826,915（舊上限＋100,000，沿 v513 機制）。
# v20a85 POSTER85 靜態測試（B3 重寫做刪除契約，v528 J3 改做接線契約）：v20a85 POSTER85 模組已刪——
# POSTER85_IDS／poster85File／POSTER59_DATA 一律唔再存在；poster59Path（v528 J3）接檔案路徑
# assets/posters/poster-<gigId>.webp，無效 id 回空，缺檔顯示層 onerror 降級。
# 留返：NOTES 歷史檔在位、assets/posters/*.webp 檔在磁碟（檔名帶舊 id，P-A 先處理）、SAVE/softRev/?v= 冇變。
# v513 UI111 F0：上限重訂——主檔 v512 已 5,626,881 字節，離舊上限 5,626,915 只差 34 字節，
# v512 fix1／fix2 期間三次超上限，靠精簡註解先壓返落去。主檔自然增長（每輪 UI 修復約 +1–3KB）
# vs 上限原意（防主檔無節制脹大）——舊上限已無 headroom，重訂為 5,726,915（舊上限＋100,000，
# 約 20 輪 headroom）。詳見 NOTES_V20A513_UI111.md §F0。
import io, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ipath = os.path.join(ROOT, 'index.html')
html = io.open(ipath, encoding='utf-8').read()
fails = []
def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond: fails.append(name)

ok('SAVE key 冇變', 'starVolunteer_map_v19w' in html)
ok('softRev 冇變', '"s107"' in html or "'s107'" in html)
ok('產品 ?v= 冇變', 'v20a10' in html)
ok('NOTES_V20A85 文件在位（歷史留檔）', os.path.exists(os.path.join(ROOT, 'NOTES_V20A85_POSTER.md')))
ok('B3 POSTER85 模組標記已刪', 'v20a85 POSTER85' not in html)
ok('B3 POSTER85_IDS 已刪', 'const POSTER85_IDS' not in html)
ok('B3 poster85File 已刪', 'function poster85File(gigId)' not in html)
ok('B3 檔案參照查表已刪', '"assets/posters/" + poster85File(gigId)' not in html)
ok('B3 POSTER59_DATA 已刪', 'const POSTER59_DATA' not in html)
ok('J3 poster59Path 接檔案路徑（唔再係 stub）', 'function poster59Path(gigId)' in html and 'return "assets/posters/poster-" + gigId + ".webp";' in html)
ok('J3 poster59Path 無效 id 回空', 'if(!gigId || typeof gigId !== "string" || !gigId.trim()) return "";' in html)
ok('B3 assets/posters 圖檔留喺磁碟（D-12 先處理）', os.path.isdir(os.path.join(ROOT, 'assets', 'posters')) and len(os.listdir(os.path.join(ROOT, 'assets', 'posters'))) > 0)
size = os.path.getsize(ipath)
ok('主檔冇脹大（上限 v583 用戶批准放寬為 6,026,915（舊上限＋100,000，沿 v513／v525／v528 機制），沿 v513／v525 機制：舊上限＋100,000）', size < 6026915)

if fails:
    print('FAILURES:', ' | '.join(fails)); sys.exit(1)
print('ALL PASS')
