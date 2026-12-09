# -*- coding: utf-8 -*-
# v20a66 YEARS66 靜態測試：epoch／副題／評核鍵／gigsByYear remap／玩家面年份字眼（v228：遷移已刪）。
# 反證：喺 v20a65 index 上行會 FAIL。
# 用法：python3 tests/test_years66_static.py [path-to-index.html]
import re, sys
from pathlib import Path
p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / 'index.html'
src = p.read_text(encoding='utf-8')
fails = []
def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond: fails.append(name)

ok('START epoch = 1990-01-01（v20a67 JAN67 改 1 月開局）', 'const START = { y:1990, m:1, d:1 }' in src)
ok('開始畫面副題 1990', '<p class="start-sub">1990 · 片場星途</p>' in src)
ok('新遊戲注腳 1990 年冬（v20a67 開局季節）', '1990 年冬 · 由零開始' in src)
ok('開場 modal 日期改動態衍生（v20a67）', 'b01-head524' in src and '· 深水埗唐樓</div>' in src and '1990年3月7日' not in src)
ok('YEARS66 block 存在', '/* ===== v20a66 YEARS66' in src and 'function years66Walk' in src and 'function years66GigRemap' in src)
ok('normalizeGigRecord 掛 years66GigRemap', 'try{ years66GigRemap(o); }catch(_y66){}' in src)
m = re.search(r'function normalizeSaveObj\(o\)\{(.*?)\n\}', src, re.S)
ok('normalizeSaveObj 冇遷移呼叫（v228 已刪四個 MigrateSave）', bool(m) and 'MigrateSave' not in m.group(1))
ok('fresh() 留 years66Shifted 印（v228：遷移已刪，格式相容）', 'years66Shifted:1,' in src)
ok('CONSEQ61_REVIEWS 鍵 1990/1991', re.search(r'1990:\s*\{\s*floor:\s*45', src) is not None and re.search(r'1991:\s*\{\s*floor:\s*120', src) is not None)
ok('E7 場景 variant 用 review1991', 'if(v==="review1991")' in src)
ok('冇 review1988 殘留字串', 'review1988' not in src)
ok('生活費年份閘 1991/1992', 'if(yr>=1991){' in src and 'let up = (yr>=1992) ? 60 : 30;' in src)
ok('B3 gigsByYear 新庫直寫（三年，唔再五包 remap）', 'STORY_WIRE.gigsByYear[yy] = { version: gigsNew.version' in src and 'STORY_WIRE.gigsByYear[1990] = gigsPack;' not in src and 'STORY_WIRE.gigsByYear[1993] = gigs1991;' not in src)
ok('B3 gigsByYear 初值鍵 1990–1992（三年）', 'gigsByYear: { 1990: null, 1991: null, 1992: null }' in src and 'gigsByYear: { 1990: null, 1991: null, 1992: null, 1993: null, 1994: null }' not in src)
ok('移民潮芬姐閘 1991', 'yearSeasonNow().year < 1991) return false' in src)
ok('移民潮到期式 1991夏/1992', 'const due = (ys.year===1991 && ys.season==="夏") || ys.year>=1992;' in src)
ok('choice47 commit 窗口仲係 1992 秋', src.count('choice47SeasonReached(1992, "秋")') == 1)
ok('choice47 移民空位閘改 1990 秋（v217 D7）', src.count('choice47SeasonReached(1990, "秋")') == 2)
ok('程天諾預熱 fromYear 1992 齊', 'fromYear:1992' in src)
ok('結局閘文字 1992 年冬', '去到 1992 年冬、台慶之後那一晚' in src and '"1992 年冬 · 三年埋單"' in src)  # v20a136：fallback 由「頒獎禮前夕」改做「台慶之後」
ok('STORY_GATE_3Y N17 yearEq 1992', 'N17: { needDone: ["N16"], weekMin: 153, yearEq: 1992' in src)  # v20a136：閘加 weekMin 153
ok('id 內嵌年份解析 +2 守衛齊（years66ShiftYear 常量形式＋新庫守衛）', 'function years66ShiftYear' in src and 'YEARS66_OLD_MIN' in src and 'YEARS66_SHIFT' in src and 'isGig229DisplayYear' in src)
ok('SAVE key 不變', 'starVolunteer_map_v19w' in src)
print('\nFAILURES: ' + str(len(fails)) + ((' -> ' + ' | '.join(fails)) if fails else ''))
sys.exit(1 if fails else 0)
