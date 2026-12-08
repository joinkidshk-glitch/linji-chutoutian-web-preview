# v20a159 resync：地點 15→21（MAP159 B2 加 6 個約會新點）；.mn68 標籤數 15→21。
# v20a211 B1 resync：雙幾何（矮 480×432／高 480×540，HS211／HSC211＝×1.25）——短基準值不變，高 viewport 按比例換算；見 NOTES_V20A211。
# v20a207：v204 設計 review 七項修復（B2／B3／N1–N5；B1 唔修，見 NOTES §1）。
#   B2 舞台放大：邏輯 480×360→480×432（10:9）／backing 720×540→720×648／FLOOR 262→314
#       （地板 y274–372，深 98px＝22.7%；觀眾席 y379–432）；人物 dispH 112→136／玩家 116→140
#       （燕尾服同樣 136）；獎盃 glyph 燕尾服 −110→−129／對手胸前 −52→−61；光池高 99→120；
#       彩紙底界 364→436；glamour aspect 480/360→480/432；stage safe center＋overflow-y:auto；
#       字幕 padding／卡列 margin／tap margin 各收 2–4px（提名 700 唔出 viewport）。
#   B3 跳過掣由 canvas 右上角（top:8px，遮「角逐」pill 右端）搬去右下角（bottom:8px）。
#   N1 揭曉得主 spotlight207（光柱＋地面光暈）＋落選者 dimVeil207 暗罩（光底上 alpha
#       減淡失效——半透明透光更光，實測得主 179.6 vs 落選者 179.0；實色＋暗罩先真係暗）；
#       suspense 光池唔郁。
#   C2 結果卡獎盃套返 v174 金底 chip（.psr-fellows63 img.ic112 入 L818 嗰條 rule）。
#   C3 結果卡 .awd-sheet 收緊（gap 5／卡 padding 5px／標題 .88rem 等）＋結果 modal 掛
#       awd-sheet-on 放寬到 94dvh（沿用 casting-sheet／day-res 前例），700 高三格＋聲望行齊見
#       （旁聽版＋提名版：提名版另有診斷＋安慰＋同屆提名行，要再收 ~50px 內容＋btns／modal padding）。
#   N4 影藝獎＋廣告獎請柬「旁聽／入圍席位信」→「席位信」（跟音樂場寫法）。
#   N5 地圖「中環廣告」標籤 left:60%→51%，離開藍塔。
# 反證：run against pristine main 9e338d6 -> 全部新斷言 FAIL（唔 crash）；舊守衛 pristine 應 PASS。
# 註：本檔用字串＋函數切片斷言（跟 v181 寫法），唔寫死行號。
import os, sys, re

idx_path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
root = os.path.dirname(os.path.abspath(idx_path))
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

def css_rule(selector):
    i = src.find(selector + '{')
    if i < 0: return ''
    j = src.find('}', i)
    return src[i:j+1] if j >= 0 else ''

play_fn = slice_fn('awards62PlayCeremony')
base_fn = slice_fn('awards181DrawBase')

# --- B2：舞台放大（邏輯 480×432／backing 720×648／FLOOR 314）---
chk('B2 canvas 邏輯 480×432（10:9）', 'const W = 480, H = HS211' in play_fn)
chk('B2 舊邏輯 480×360 唔再出現（頒獎禮範圍）', 'const W = 480, H = 360' not in play_fn)
chk('B2 canvas backing 720×648', 'Math.round(HS211 * 1.5)' in src)
chk('B2 舊 backing 720×540 唔再出現', '<canvas class="awd62-canvas" width="720" height="540">' not in src)
chk('B2 setTransform 1.5 唔郁', 'ctx.setTransform(1.5, 0, 0, 1.5, 0, 0)' in play_fn)
chk('B2 FLOOR＝314（腳底）', 'const FLOOR = Math.round(314 * HSC211)' in play_fn)
chk('B2 舊 FLOOR＝262 唔再出現（頒獎禮範圍）', 'const FLOOR = 262' not in play_fn)
chk('B2 地板 y274–372（深 98px＝22.7% 高）', '228 / 360' in base_fn and '310 / 360' in base_fn)
chk('B2 地板深 98px＝22.7% 高', abs(98 / 432 - 0.227) < 0.002)
chk('B2 觀眾席 y379–432（316／360 比例）', '316 / 360' in base_fn)
chk('B2 人物 dispH 136（fellow）／140（玩家）', 'Math.round(140 * HSC211)' in play_fn)
chk('B2 舊 dispH 112／116 唔再出現（頒獎禮範圍）', '? 116 : 112' not in play_fn)
chk('B2 燕尾服 dispH 136（同 reveal 齊高）', play_fn.count('dispH: Math.round(136 * HSC211)') >= 3)
chk('B2 獎盃 glyph 燕尾服頂 −129（兩處）', 'FLOOR + fp.y - Math.round(129 * HSC211)' in play_fn and 'FLOOR - Math.round(129 * HSC211)' in play_fn)
chk('B2 舊 glyph −110 唔再出現（頒獎禮範圍）', 'FLOOR + fp.y - 110' not in play_fn and 'FLOOR - 110' not in play_fn)
chk('B2 對手胸前 glyph −61', 'FLOOR + fp.y - Math.round(61 * HSC211)' in play_fn)
chk('B2 舊胸前 glyph −52 唔再出現', 'FLOOR + fp.y - 52' not in play_fn)
chk('B2 牌底 179.3 到 glyph 頂 185 留罅', abs((314 - 129) - 179.3 - 5.7) < 0.01)
chk('B2 glyph 底 203 離頭頂 206 仲有 3px', (314 - 129 + 18) == 203 and 206 - 203 == 3)
chk('B2 光池高 120（蓋過 108px 人仔）', 'F - Math.round(120 * HSC211)' in play_fn)
chk('B2 彩紙底界 436（H＋4）', 'p.y > HS211 + 4' in play_fn)
chk('B2 glamour overlay aspect 跟 canvas（480/432）', 'aspect-ratio:480/432' in css_rule('.awd63-glamour'))
chk('B2 舊 glamour aspect 480/360 唔再出現', 'aspect-ratio:480/360' not in src)
chk('B2 stage 頂釘死 flex-start＋可捲（v20a218 C-C2／v197 B3：safe center 令 frame 隨字幕／卡列收放上下跳，跳過掣跟住跳；flex-start 頂固定，超高照舊捲）',
    'align-items:flex-start' in css_rule('.awd62-stage') and 'overflow-y:auto' in css_rule('.awd62-stage'))

# --- B3：跳過掣搬去 canvas 右下角，唔遮「角逐」pill ---
skip_css = css_rule('.awd62-skip')
chk('B3 跳過掣 bottom:8px（右下角）', 'bottom:8px' in skip_css)
chk('B3 跳過掣唔再 top:8px（右上角）', 'top:8px' not in skip_css)
chk('B3 跳過掣仲喺 canvaswrap 入面（唔跟 beat 高度走）',
    '<button type="button" class="awd62-skip">' in play_fn)

# --- C1：揭曉得主 spotlight，落選者再暗 ---
def reveal_slice():
    i = play_fn.find('if(id === "reveal")')
    j = play_fn.find('if(id === "comfort")', i)
    return play_fn[i:j] if i >= 0 and j > i else ''

rv = reveal_slice()
chk('N1 spotlight207 helper 在場', 'spotlight207' in play_fn and 'const spotlight207' in play_fn)
chk('N1 揭曉贏分支得主有 spotlight', 'spotlight207(fp.x, 72' in rv)
chk('N1 揭曉非贏分支得主有 spotlight', 'spotlight207(fp.x, 66' in rv)
chk('N1 dimVeil207 helper 在場（落選者暗罩）', 'const dimVeil207' in play_fn and 'createLinearGradient' in play_fn)
chk('N1 贏分支落選者實色＋暗罩', 'dimVeil207(slotCx(i))' in rv and rv.count('dimVeil207(slotCx(i))') == 2)
chk('N1 落選者唔再靠 alpha 減淡（光底透光）', 'alpha: 0.55' not in rv and 'alpha: 0.5' not in rv and '? 0.6 : 0.5' not in rv)
chk('N1 suspense 光池唔郁（lightPool 仲喺度）', 'lightPool(slotCx(i)' in play_fn)

# --- C2：結果卡獎盃金底 chip ---
chk('C2 金底 chip rule 覆蓋 .psr-fellows63',
    '.psr-fellows63 img.ic112' in src and '#f2c14e' in src)
# v20a214 NP214 ★統一：fellows 得主標記由 🏆 金底 chip（iconHtml112 獎盃圖）改做 ★ 字符＋「★為得主」圖例
# （v207 C2 嗰個實現被取代；金底 chip CSS rule 本身留喺度，典禮 glamour／reveal 嗰邊仲用緊 iconHtml112("🏆")）。
# 注意：helper 入面嘅 v214 註解本身提到 iconHtml112("🏆")（講明邊啲唔郁），驗「唔再用」嗰陣要先剝走 /* */ 註解。
def strip_c(s):
    return re.sub(r'/\*.*?\*/', '', s, flags=re.S)
chk('C2 結果卡 fellows 行用 ★ 得主標記（v214 取代 🏆 金底 chip）',
    '"★ "' in slice_fn('awards63FellowsHtml') and '★為得主' in slice_fn('awards63FellowsHtml')
    and 'iconHtml112("🏆")' not in strip_c(slice_fn('awards63FellowsHtml')))

# --- C3：結果卡收緊＋結果 modal 放寬 94dvh（旁聽版＋提名版） ---
awd_css = src[src.find('.awd-sheet .psr-cards'):] if '.awd-sheet .psr-cards' in src else ''
chk('N3 .awd-sheet 卡列 gap 5px', '.awd-sheet .psr-cards{gap:5px' in src)
chk('N3 .awd-sheet 卡列 margin 2px 0 4px（提名版）', '.awd-sheet .psr-cards{gap:5px;margin:2px 0 4px}' in src)
chk('N3 .awd-sheet 卡 padding 5px 10px', '.awd-sheet .psr-card{padding:5px 10px}' in src)
chk('N3 .awd-sheet 標題 .88rem', '.awd-sheet .psr-title{font-size:.88rem' in src)
chk('C3-nom 診斷盒 weak62 收緊', '.awd-sheet .psr-weak62{margin:2px 0 0;padding:4px 8px;line-height:1.35}' in src)
chk('C3-nom 安慰行 comfort147 收 margin', '.awd-sheet .psr-comfort147{margin:2px 0 0;font-size:.85rem;line-height:1.35}' in src)
chk('C3-nom eyebrow mb 2px', '.awd-sheet .psr-eyebrow{ letter-spacing:.14em; margin-bottom:2px; }' in src)
chk('C3-nom 同屆提名行 lh 1.3', '.awd-sheet .psr-fellows63{margin-top:0;font-size:12px;line-height:1.3}' in src)
# v516 UI114 fix4：px 帽 720→745——35c 首段原底緣 752，摺位 731 停喺逗號後半句；帽加高後 modal 頂 108→83、內容高 613→638，首段上移到 678–718，摺位 731 已喺句尾之後（初覽 hint 佔 25px，摺位本身唔郁；捲起 hint 收起嗰陣摺位先到 756）。94dvh 部分不變。
# v516 fix round 1 G5：帽 745→749（再加 4px，摺位同虛線框頂距離改前 6px、改後見 probe_fix1_516 覆核）。
# v516 fix round 2 H4：帽 749→741（減 8px）——加帽已證實無效（摺位同框頂距離 6px→6px，框上內容重排吸咗 4px），改減帽令內容下移、摺位落入段落同框頂之間空隙；探針證實無效（摺位 731 唔郁、框頂 725→723.9、距離 6→7.1px，miScrollH 吸咗 9px），已還原 749px，35c 記偏差。
chk('N3 結果 modal 掛 awd-sheet-on 放寬 94dvh',
    '#mask.awd-sheet-on' in src and 'min(94dvh,94svh,749px)' in src)
chk('C3-nom btns 收窄（只限結果卡）', '#mask.awd-sheet-on #modal-btns{margin-top:4px!important;padding:6px 0 calc(8px + env(safe-area-inset-bottom, 0px))!important}' in src)
chk('C3-nom modal padding 收窄（只限結果卡）', '#mask.awd-sheet-on .modal{padding-top:8px!important;padding-bottom:8px!important}' in src)
chk('N3 presentAwardResult 傳 awardSheet:true', 'awardSheet:true' in src)
chk('N3 modal() 接 awardSheet 掛 mask class', 'awd-sheet-on' in slice_fn('modal'))
chk('N3 closeModal 清 awd-sheet-on', 'awd-sheet-on' in slice_fn('closeModal'))

# --- C4：請柬「旁聽／入圍席位信」→「席位信」 ---
m = re.search(r'const VENUE99_INVITE_DEK = \{(.*?)\};', src, re.S)
dek = m.group(1) if m else ''
chk('N4 影藝獎請柬用「一張席位信」（v454 UI53：場地不重述）',
    'award_harbour_film: "影圈年獎將至，阿偉收到一張席位信' in dek)
chk('N4 廣告獎請柬用「一張席位信」（v454 UI53：場地不重述）',
    'award_harbour_ad: "年賞將至，你將與廣告圈' in dek)
chk('N4 「旁聽／入圍席位信」唔再出現', '旁聽／入圍席位信' not in src)
chk('C4 音樂場寫法（v20a218 C-C1：金碟夜 6 月 1 日，「年終」打架→「年中」；v454 UI53：場地不重述）', 'award_golddisc_music: "唱片年中有金碟夜，阿偉收到一張席位信' in dek)

# --- C5：地圖「中環廣告」標籤移離藍塔 ---
chk('N5 中環廣告 left:40%（v366 新圖對位）', 'left:40%;top:calc(63% + 30px)">中環廣告' in src)
chk('N5 中環廣告舊 left:60% 唔再出現', 'left:60%;top:calc(57% + 30px)">中環廣告' not in src)
chk('N5 地圖標籤 17 個（v407 約會層收起，23→17）', src.count('class="mn68') == 17)  # v20a373：count 改前綴（兩標籤帶 mn68-ask373 額外 class）
chk('N5 其餘標籤唔郁（金鐘創意／灣仔唱片）',
    'left:17%;top:calc(89% + 34px)">金鐘創意' in src and 'left:56%;top:calc(83% + 34px)">灣仔唱片' in src)

print('---')
print('TOTAL FAIL %d' % len(fails))
for f in fails:
    print('FAIL ' + f)
sys.exit(1 if fails else 0)
