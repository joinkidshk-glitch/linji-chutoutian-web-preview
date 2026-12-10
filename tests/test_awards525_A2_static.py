# v525 A2 頒獎真相 static tests：
# 單一事實來源 awardsTruth525＋三態 copy awardsAwardCopy525；頂欄／進度／上台／宣佈／
# 報紙大標／請柬／獎項頁全部讀佢；頒獎報紙相一律裁橫額。
# 反證：對 v524 落地 main index 行 → awardsTruth525 唔存在 → FAIL（唔 crash）。
import sys

idx_path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
src = open(idx_path, encoding='utf-8').read()
fails = []

def chk(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

def slice_fn(name):
    i = src.find('function ' + name + '(')
    if i < 0: return ''
    depth = 0
    j = src.find('{', i)
    for k in range(j, len(src)):
        if src[k] == '{': depth += 1
        elif src[k] == '}':
            depth -= 1
            if depth == 0: return src[i:k+1]
    return ''

# --- 1. truth helper 在位 ---
chk('A2 truth helper awardsTruth525 在位', 'function awardsTruth525(pack)' in src)
chk('A2 三態 copy awardsAwardCopy525 在位', 'function awardsAwardCopy525(pack' in src)
chk('A2 獎名查表 awardsAwardLabel525 在位', 'function awardsAwardLabel525(' in src)
truth_fn = slice_fn('awardsTruth525')
chk('A2 truth 輸出席位三態（declined／nominee／gallery）',
    '"declined"' in truth_fn and '"nominee"' in truth_fn and '"gallery"' in truth_fn)
chk('A2 truth 輸出玩家格＋全晚格（playerCats／nightCats）',
    'playerCats' in truth_fn and 'nightCats' in truth_fn)
chk('A2 truth 全晚格優先用 awards208NightCats', 'awards208NightCats' in truth_fn)

# --- 2. 頂欄＋進度讀 truth ---
play_fn = slice_fn('awards62PlayCeremony')
chk('A2 頂欄讀 truth（唔再齋用 pack.categories.length）', 'awardsTruth525(pack)' in play_fn)
chk('A2 頂欄觀禮寫席位觀禮', '席位' in play_fn and '觀禮' in play_fn)
chk('A2 頂欄推辭寫電視轉播', '電視轉播' in play_fn)
chk('A2 進度分母用全晚格數（night208.length）', 'night208.length' in play_fn)
chk('A2 上台／出卡跟 isPlayer 唔跟 isFocus', 'isPlayer' in play_fn and 'cs.isFocus' not in play_fn)
chk('A2 贏線 0.875 唔郁', 'AWARDS62_WIN_LINE = 0.875' in src)

# --- 3. 舞台逐格跟 isPlayer ---
night_fn = slice_fn('awards208NightCats')
chk('A2 nightCats 有 isPlayer（唔止 isFocus）', 'isPlayer' in night_fn)
beats_fn = slice_fn('awards62CeremonyBeats')
chk('A2 beats 提名人／揭曉／walkup／comfort 跟 isPlayer', beats_fn.count('isPlayer') >= 4)
chk('A2 beats 推辭／觀禮唔當玩家贏（best !== "gallery" 閘）', 'best !== "gallery"' in beats_fn)

# --- 4. 結果報紙＋晨報共用 copy ---
result_fn = slice_fn('renderAwardResultHtml')
chk('A2 結果報紙大標用三態 copy', 'awardsAwardCopy525(pack)' in result_fn)
chk('A2 結果報紙觀禮寫一晚總述', '在觀禮席見證' in result_fn)
chk('A2 結果報紙同屆提名行標獎名', '同屆提名（' in result_fn)
chk('A2 結果報紙大標由三態 copy 出（press 只留做冇 truth 嘅後備）', 'copy525res.headline' in result_fn)
news_fn = slice_fn('enqueueNewspaperFromAward')
chk('A2 晨報同樣用三態 copy', 'awardsAwardCopy525' in news_fn)
chk('A2 晨報 fameDelta 口徑唔郁（贏 5／入圍 2／觀禮 1／推辭 0）',
    'bucket==="award_win" ? 5 : 2' in news_fn and 'fameDelta: 1' in news_fn and 'fameDelta: 0' in news_fn)

# --- 5. 請柬 ---
invite_fn = slice_fn('renderAwardInviteHtml')
chk('A2 入圍請柬加全晚格數句', '全晚共頒發' in invite_fn and '你競逐其中' in invite_fn)
inv_bit = slice_fn('awards63InviteBitHtml')
chk('A2 觀禮請柬唔出同屆提名（只限非 gallery 先出）', 'pack.tier !== "gallery"' in inv_bit)
chk('A2 請柬同屆提名標獎名', '同屆提名' in inv_bit and 'focusLabel525' in inv_bit)

# --- 6. 獎項頁 ---
pane_fn = slice_fn('renderAwardsPane62')
chk('A2 獎項頁分兩段（入圍與得獎／觀禮紀錄）', '入圍與得獎' in pane_fn and '觀禮紀錄' in pane_fn)
chk('A2 獎項頁逐格查獎名（唔估、唔出 id）', 'awardsAwardLabel525' in pane_fn and '獎項紀錄' in pane_fn)
chk('A2 獎項頁日期由 dayIndex 出真日期', 'fmtNewspaperDate(e.dayIndex)' in pane_fn)
chk('A2 獎項頁推辭照列賽果、標未親身出席', '未親身出席' in pane_fn)
chk('A2 獎項頁有逐格總帳', '獎項總帳' in pane_fn)
chk('A2 獎項頁觀禮唔出憑《》／同屆提名（fellowsTxt 只做當晚得主）',
    'fellowsTxt' in pane_fn and '當晚得主' in pane_fn)
chk('A2 獎項頁觀禮段可摺疊', '<details' in pane_fn)

# --- 7. 報紙相一律裁橫額 ---
photo_fn = slice_fn('np214AwardPhoto214')
chk('A2 頒獎報紙相一律裁橫額（唔再按金碟夜分流）',
    'const cropBanner398 = true' in photo_fn and 'indexOf("金碟夜")' not in photo_fn)

# --- 唔郁嘅嘢 ---
chk('A2 唔改抽格隨機（1–2 格）', '1 + (Math.random()<0.45' in src)
chk('A2 SAVE key 不變', 'starVolunteer_map_v19w' in src)
chk('A2 唔直改 content pack', 'content/STUB_AWARDS' not in src and 'content/SCHEMA_AWARDS' not in src)

print()
if fails:
    print('FAILED: %d -> %s' % (len(fails), ' | '.join(fails)))
    sys.exit(1)
print('ALL PASS')
