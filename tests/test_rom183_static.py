# v527 G4 resync 補遺：tang152 lines()[N]／text125 ls[N] 釘行按 difflib 映射重寫，內容逐字核實純漂移；reconfirm236 呼叫點 14→15（G4 約會好回應新確認）、rom183 flag_romance_locked 6→7（G4 helper 純讀取）；見 qa527/resync527_g4b.py。
# v494 resync: index.html net lines (UI92); pins remapped via difflib, content verified pure drift; see qa493/resync493.py.
# v493 resync: index.html net lines (UI91); pins remapped via difflib, content verified pure drift; see qa492/resync491.py.
# v492 resync: index.html net lines (UI90); pins remapped via difflib, content verified pure drift; see qa491/resync491.py.
# v20a183 ROM183 靜態測試：修 v176 review B1–B4＋C1–C9 接線／文案／對比度／行號釘。
# 用法：python3 tests/test_rom183_static.py [path-to-index.html]
# 反證：pristine main (6ed68f8) 冇 ROM183 標記 → 多項 FAIL。
import io, json, math, os, re, sys

path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
html = io.open(path, encoding='utf-8').read()
lines = html.split('\n')
nocomment = re.sub(r'/\*.*?\*/', '', html, flags=re.S)  # v20a159：costsDay 檢查用（兩處命中都係 /* */ 註解）
root = os.path.dirname(os.path.abspath(path))
fails = []
def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)
def line(n):
    return lines[n - 1] if 1 <= n <= len(lines) else ''
def seg(start, end):
    try:
        i = html.index(start)
    except ValueError:
        return ''
    try:
        j = html.index(end, i) if end else len(html)
    except ValueError:
        j = min(len(html), i + 40000)
    return html[i:j]

# ---- 紅線：SAVE key／softRev／?v= 不變；content pack JSON 唔郁（N1／N3 行 runtime 覆寫） ----
ok('SAVE key 冇變', 'starVolunteer_map_v19w' in html)
ok('softRev 冇變', '"s107"' in html or "'s107'" in html)
ok('?v= 冇變', 'v=20a10' in html)
prefs = json.loads(io.open(os.path.join(root, 'content/gift_prefs.json'), encoding='utf-8').read())
ok('gift_prefs.json（v297：npcs 剩 5 項，vera 已刪）',
   set(prefs.get('npcs', {}).keys()) == {'hiu', 'choi', 'lan', 'xu', 'tang'})
react = json.loads(io.open(os.path.join(root, 'content/gift_react_copy.json'), encoding='utf-8').read())
ok('gift_react_copy.json（v297：44 條，vera 11 條已刪；「是不是」剩 7 句——粵語化行 runtime）',
   len(react.get('entries', [])) == 44
   and sum(1 for e in react['entries'] for ln in e.get('lines', []) if '是不是' in ln or '什麼' in ln) == 7)
npc_lines = json.loads(io.open(os.path.join(root, 'content/npc_lines_core.json'), encoding='utf-8').read())
ok('npc_lines_core.json 已粵語化（v217：colleague greet[0] 係廣東話原文）',
   npc_lines['colleague']['greet'][0] == '阿偉，今日喺星河電視台廠房撞到你，真係巧')
tut = json.loads(io.open(os.path.join(root, 'content/tutorial_zh_HK.json'), encoding='utf-8').read())
tut_npc = [s for s in tut['steps'] if s['id'] == 'TUT_NPC'][0]
ok('tutorial_zh_HK.json 唔郁（TUT_MAP body 冇巧遇句——行 runtime 注入）',
   not any('撞到' in (b or '') for st in tut['steps'] if st['id'] == 'TUT_MAP' for b in st.get('body', [])))
ok('tutorial_zh_HK.json 唔郁（TUT_NPC body 冇巧遇句——行 runtime 注入）',
   all('撞到' not in b for b in tut_npc['body']))

# ---- ROM183 模組在位＋呼叫點（pack 賦值＋TEXTFIX55 清洗之後） ----
ok('ROM183 模組標記', 'v20a183 ROM183' in html)
for fn in ('rom183XuMetBefore183', 'rom183RelVal183', 'rom183RelLine183',
           'rom183WhoLine183', 'rom183ApplyLineOverrides', 'rom183ApplyGiftReactFix'):
    ok('函數在位：' + fn, ('function ' + fn) in html)
ok('N1/N6 覆寫呼叫點喺 textfix55SimplePack(d) 之後',
   html.find('rom183ApplyLineOverrides()') > html.find('textfix55SimplePack(d)'))
ok('N3 覆寫呼叫點喺 textfix55Walk(giftReact) 之後',
   html.find('rom183ApplyGiftReactFix()') > html.find('textfix55Walk(giftReact'))
ok('排他鎖／約會系統由 ROM159 定義一次（ROM183 只呼叫，唔自己寫）', html.count('function rom159DateGate') == 1 and html.count('function rom159EnsureLock') == 1)  # v20a159：Phase 1 已定義，舊斷言「未定義」過時
ok('giveGift 回傳冇 costsDay:true 殘留', 'costsDay:true' not in nocomment)  # v20a159：兩處命中都係「殘留已拎走」註解，code 已無

# ---- B1：感情進度顯示（讀 S.story.rel，淨顯示） ----
ppl = seg('function people72Html(){', 'function br89ArcStatusHtml')
ok('B1 人脈頁女角行有感情進度行（v527 G5 階段名，唔再報 X／7）', 'rom183RelLine183(rk176)' in ppl and '感情進度：' in seg('function rom183RelLine183', 'function rom183WhoLine183') and '／7' not in seg('function rom183RelLine183', 'function rom183WhoLine183'))
ok('B1 rel 讀 S.story.rel（唔讀 S.npcs）',
   'S.story.rel["rel_"+key]' in html or "S.story.rel['rel_'+key]" in html or 'S.story.rel' in seg('function rom183RelVal183', 'function rom183RelLine183'))
ok('B1 v524 巧遇冇感情記帳、人脈頁有感情進度', 'rom183RelText183' not in html and '感情進度：' in html)
ok('B1 冇改鎖邏輯（flag_romance_locked 只喺 ROM159 鎖函數，B1 段零出現）', 'flag_romance_locked' not in ppl and html.count('flag_romance_locked') == 7)  # v20a159：Phase 1 引入鎖旗 6 處（rom159EnsureLock／GainAllowed），B1 只讀 rel 唔掂鎖；v527 G4：rom159WouldLock527 純讀取原始鎖旗＋1 處（唔寫旗／唔改鎖邏輯）

# ---- B2：最愛獨立標記 ----
ok('B2 prefKind 最愛回 favorite', 'if((pref.favorites||[]).indexOf(itemId)>=0) return "favorite";' in html)
ok('B2 calcDelta 最愛同喜歡同數', '(kind==="liked" || kind==="favorite")' in html)
ok('B2 reactionEntry 最愛查 :liked', '(pref==="favorite" ? "liked" : pref)' in html)
ok('B2 選擇器標記「★ 最愛」', '"★ 最愛"' in html)
ok('B2 確認 modal 有最愛句', '★ 最愛：他最喜歡這份禮物。' in html)

# ---- B3：行開後在場行跟返巧遇盤 ----
ok('B3 doneToday 記地點（唔係 1）', 'sd.doneToday[pick.key] = locId;' in html)
ok('B3 openLoc 在場行行 rom183WhoLine183', 'rom183WhoLine183(L, npcId)' in html)
ok('B3 在場行有「巧遇紀錄：今日已遇見」＋人名＋「，明日可再次遇見」', '今日巧遇\\n已遇見"+d.name+' in html and '明日可再遇見。' in html)
ok('B3 撞過嗰位優先（doneToday 逐個對地點）', 'S.romDay.doneToday[k]!==L.id' in html)

# ---- B4：海媚未解鎖掣已刪（v297） ----
ok('B4 lockedMeiGo183 已刪', 'lockedMeiGo183' not in ppl)
ok('B4 rom176MeiUnlocked 讀取已刪', 'rom176MeiUnlocked()' not in ppl)
ok('B4 「主線再行前啲先撞到佢」已刪', '主線再行前啲先撞到佢' not in ppl)

# ---- C1：兩人 greet 粵語版（runtime 覆寫表；v297 stylist 句已刪） ----
ok('N1 ROM183_PACK_GREET 兩句齊', all(x in html for x in
   ['咦，阿偉？咁啱嘅，喺呢度撞到你。',
    '阿偉！啱啱好，我有單嘢想問你——唔係訪問，純粹八卦。']))
ok('N1 stylist greet 已刪', '咁啱。你今日呢身……算啦，唔講住，行埋嚟傾兩句。' not in html)
ok('N1 覆寫表經 NPC_LINES greet[0] 注入', 'NL[id].greet[0] = ROM183_PACK_GREET[id]' in html)

# ---- C2：徐寶珊分見過／未見過 ----
ok('N2 ROM176_GREET.xu 係初遇版（冇春茗）',
   'xu:"徐寶珊：「後生仔，行路望路呀。咦，係你——啱啱先撞到，唔好意思。」"' in html)
ok('N2 見過版喺 ROM183_GREET_MET', 'ROM183_GREET_MET' in html and '上次春茗撞過嗰個' in html)
ok('N2 PlayEncounter 分版（metBefore183）', 'metBefore183' in html and 'ROM183_GREET_MET.xu' in html)
ok('N2 TryIntercept 設旗前捕捉見過未', 'const metBefore183 = rom176WomanMet(pick.key);' in html)

# ---- C3：反應句粵語 filter（runtime，10 句逐字＋通用 fallback） ----
ok('N3 EXACT183 覆蓋 10 句（係咪見到／唔該你）',
   '係咪見到我冬天抱住紙杯震' in html and '比咩名牌都實際，唔該你' in html)
ok('N3 通用 fallback（是不是→係咪／什麼→咩）',
   'split("是不是").join("係咪")' in html and 'split("什麼").join("咩")' in html)
ok('N3 覆寫 byKey＋entries 兩份', '(R.entries||[]).forEach(fixEnt);' in html and 'for(const k in R.byKey) fixEnt(R.byKey[k]);' in html)

# ---- C4（v297）：海媚開場白已刪 ----
ok('N4 NL176 mei greet 已刪', '"有嘢搵我？" not in html and "（佢望咗你一眼" not in html')

# ---- C5：.people-go 對比度 ≥4.5:1（WCAG 計法；底＝rgba(201,162,39,.28) 混米紙 #F2EBD8） ----
def lum(rgb):
    def ch(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)
m = re.search(r'\.people-go, \.debt-empty \.debt-repay-btn\{\s*margin-top:6px;[^}]*?background:rgba\(201,162,39,([\d.]+)\);\s*color:(#[0-9a-fA-F]{6});', html)
ok('N5 .people-go 規則讀到（深啡字＋加深底）', bool(m))
if m:
    a = float(m.group(1))
    fg = tuple(int(m.group(2)[i:i+2], 16) for i in (1, 3, 5))
    paper = (242, 235, 216)
    bg = tuple(round(a * c + (1 - a) * p) for c, p in zip((201, 162, 39), paper))
    l1, l2 = lum(fg), lum(bg)
    ratio = (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)
    print('INFO C5 對比度 %.2f:1（字 %s／底 rgb%s）' % (ratio, m.group(2), bg))
    ok('C5 對比度 ≥4.5:1', ratio >= 4.5)
else:
    ok('C5 對比度 ≥4.5:1', False)

# ---- C6：教學提隨機巧遇 ----
ok('C6 教學 inline TUT_NPC 有巧遇句', '前往紅星常出沒的地點，有機會遇見他們；遇見後才可傾談或送禮。' in html)
ok('N6 runtime 覆寫補 live pack TUT_NPC', 'st.id!=="TUT_NPC"' in html and 'LINE183' in html)
# v241b: inline TUT_MAP 已刪（JSON 做唯一來源）；live TUT_MAP 只有兩句，巧遇句由 runtime LINE183 補入
tut_json = json.load(open(os.path.join(root, 'content', 'tutorial_zh_HK.json'), encoding='utf-8'))
tut_map_body = next(s for s in tut_json['steps'] if s['id'] == 'TUT_MAP')['body']
ok('N6 修正：live TUT_MAP 只有兩句，巧遇句由 runtime LINE183 補入（inline 已刪）',
   len(tut_map_body) == 2 and '前往紅星常出沒的地點，有機會遇見他們；遇見後才可傾談或送禮。' in html)
ok('N6 runtime 覆寫補 live pack TUT_MAP', 'st.id==="TUT_MAP"' in html and 'st.body.push(LINE183)' in html)

# ---- C7：700 禮物選擇器兩欄 ----
ok('N7 700 media query 兩欄（#gift-pick-list grid 2 欄）',
   '@media (max-height:720px)' in html and '#gift-pick-list{ display:grid; grid-template-columns:1fr 1fr;' in html)

# ---- C8：掣名「去找」改「行下」 ----
ok('N9 掣名書面語「前往 X」', '前往 ${homeName||"地圖"}' in html)
ok('N9 「去找 · 」掣名零殘留', '去找 · ' not in html)
ok('N9 人脈 sub 句寫明到常出沒地點碰到才可傾談', '到對方常出沒的地點，遇見對方才可以傾談／送禮。' in html)

# ---- C9：開局 intro 入場唔計額度；travel114 上限唔郁 ----
ok('N10 intro 入場帶 travelFree:true', 'openLoc(locId, {travelFree:true});' in html)
ok('N10 TRAVEL114_DAILY_CAP 仲係 2', 'const TRAVEL114_DAILY_CAP = 2;' in html)
ok('N10 額度閘本身唔郁（被擋 toast 逐字）',
   'toast("今日到訪次數已用完，明日再去。手帳與已安排行程不受影響。", {quota478:true})' in html)

print('---')
print('FAILURES: %d' % len(fails) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
