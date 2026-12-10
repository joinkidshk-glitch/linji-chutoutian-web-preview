# v528 J7 作品牆搜尋＋典禮揭曉 static tests：
# (a) 牆頂片名搜尋框（即時過濾，讀 e.work）；(b)「其他」掣；(c)「得獎」篩選（讀 S.awardsLog repTitle）；
# (d)「？」卡獎項名小字；(e)「只睇我入圍嗰格」跳格掣；(f) 請柬改列全晚表；(g) 請柬／報紙／舞台語言統一。
# 反證：對 v527 落地 main index 行 → worksWall526.q／awardsTruth525 invite 讀法唔存在 → FAIL（唔 crash）。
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

def css_rule(sel):
    i = src.find(sel + '{')
    if i < 0: return ''
    j = src.find('}', i)
    return src[i:j+1] if j >= 0 else ''

wall_fn = slice_fn('worksWallHtml59')
render_fn = slice_fn('renderWorksPane')
invite_fn = slice_fn('renderAwardInviteHtml')
play_fn = slice_fn('awards62PlayCeremony')

# --- (a) 搜尋框 ---
chk('J7a 牆狀態有 q（片名搜尋）', 'q:""' in src and 'worksWall526' in src)
chk('J7a 搜尋框在牆頂（data-works528-q＋placeholder）', 'data-works528-q' in wall_fn and '搜尋片名' in wall_fn)
chk('J7a 搜尋讀現成 e.work（唔使新數據）', 'e.work' in wall_fn and 'toLowerCase()' in wall_fn)
chk('J7a 打字即時過濾（oninput＋還原 focus／caret）', 'el.oninput' in render_fn and 'data-works528-q' in render_fn and 'setSelectionRange' in render_fn)

# --- (b) 其他掣 ---
chk('J7b 「其他」掣在牆頂（other 桶有掣）', 'chip526("other","其他")' in wall_fn)
chk('J7b other 桶計數在場', 'other:0' in wall_fn)

# --- (c) 得獎篩選 ---
chk('J7c 牆狀態有 won', 'won:false' in src)
chk('J7c 得獎集唯讀 S.awardsLog repTitle＋won（唔改存檔）', 'function worksWallWonTitles528' in src and 'S.awardsLog' in src and 'repTitle' in src and 'outcome==="won"' in src)
chk('J7c 「得獎」掣在牆頂（帶計數）', 'data-works526-won' in wall_fn and '得獎 ' in wall_fn)
chk('J7c 得獎掣委派切換 won', 'data-works526-won' in render_fn)

# --- (d) 「？」卡獎項名 ---
chk('J7d 卡片數據帶獎項名（cat）', 'cat: cat528' in play_fn or 'cat528' in play_fn)
chk('J7d 卡帶 data-cat528', 'data-cat528' in play_fn)
chk('J7d 未揭曉卡 ::after 出獎項名（attr，不劇透得主）', 'attr(data-cat528)' in src and '.awd63-card:not(.show)[data-cat528]::after' in src)

# --- (e) 跳格掣 ---
chk('J7e 跳格掣在舞台（只睇我入圍嗰格）', 'awd62-skipmine528' in play_fn and '只睇我入圍嗰格' in play_fn)
chk('J7e 觀禮之夜唔出跳格掣（best gallery／declined 閘）', 'best !== "gallery"' in play_fn and 'declined165' in play_fn)
chk('J7e 跳格去下一格玩家格 catTitle（結果卡照出，唔改 beats）', 'nextPlayerBeat528' in play_fn and 'catTitle' in play_fn)
chk('J7e 跳格掣跟 glamour 收起', 'jumpBtn528' in play_fn and 'glamour-hide' in play_fn)

# --- (f) 請柬全晚表 ---
chk('J7f 請柬獎項列讀 awardsTruth525 nightCats（唔再淨列 pack 抽格）', 'awardsTruth525(pack)' in invite_fn and 'nightCats' in invite_fn)
chk('J7f 玩家格加「（你競逐）」標記', '（你競逐）' in invite_fn)
chk('J7f truth 讀唔到先跌返 pack 舊寫法（後備留低）', '你競逐的獎項：' in invite_fn)

# --- (g) 語言統一 ---
chk('J7g 報紙紅共用變量在位', '--np528-red:#b32020' in src)
chk('J7g 報頭名用共用變量', 'color:var(--np528-red)' in src)
chk('J7g 舞台橫額用報紙紅（色板向報紙標題靠）', 'var(--np528-red)' in css_rule('.awd181-banner'))
chk('J7g 請柬共用維港日報報頭（名＋英文＋日期行）', 'np214-masthead' in invite_fn and 'VICTORIA HARBOUR DAILY' in invite_fn and '頒獎禮請柬' in invite_fn)
chk('J7g 請柬日期行用報紙同一寫法（fmtNewspaperDate）', 'fmtNewspaperDate' in invite_fn)

# --- 紅線唔郁 ---
chk('J7 紅線：贏線 0.875 唔郁', 'AWARDS62_WIN_LINE = 0.875' in src)
chk('J7 紅線：SAVE key 唔郁', 'starVolunteer_map_v19w' in src)
chk('J7 紅線：awardsTruth525 只讀（唔改抽格 pickN）', 'pickN' in src and 'awardsTruth525(pack)' in src)

print('TOTAL FAIL ' + str(len(fails)) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
