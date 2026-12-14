# v536 resync：index.html 淨 +141 行（59685→59826；回報來源分流）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa536/resync536.py。
# v20a200 修 v194 設計 review N1＋N2・static tests：
# N1：gap 句加「今年」——邀請函閘句（awards62GateLineHtml）＋季前提示（awards62SeasonHints）
#     兩邊一齊加；計數規則本身唔郁（countYearMediumWraps 繼續按 wrappedDay 曆法年計入嗰屆，
#     gapWorks＝wrapMin－wraps；跨年唔計係既定口徑）。
# C2：旁聽請柬 rep 行分流——awards63InviteBitHtml 按 pack.tier === "gallery" 改「入場觀禮」，
#     nominee／won 照舊「爭獎」；renderAwardInviteHtml 嘅 fallback 同樣分流。
# v192 殘留（對過）：nominee「今晚獎項」行改標籤做「你爭嘅獎項」，slate 唔郁；
#     gallery 嗰邊「今晚獎項」＋（觀禮）全 slate 唔郁。
# 唔郁嘅嘢：SAVE key、softRev s107、?v=v20a10、8 款贏獎報紙 headline（v192 已驗逐字）。
# 反證: run against pristine main a1a6681 index -> v200 標記未入 -> FAIL（唔 crash）。
# 用法：python3 tests/test_awards200_static.py [path-to-index.html]
import re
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
    if i < 0:
        return ''
    depth = 0
    j = src.find('{', i)
    for k in range(j, len(src)):
        if src[k] == '{':
            depth += 1
        elif src[k] == '}':
            depth -= 1
            if depth == 0:
                return src[i:k + 1]
    return ''


# --- 反證守衛：v200 標記唔在就乾淨 FAIL，唔好逐項誤判 ---
NEED200 = ['部合資格', '入場觀禮', '你競逐的獎項']
missing200 = [s for s in NEED200 if s not in src]
if missing200:
    for m in missing200:
        chk('反證：%s 唔存在（pristine main 預期，v200 未入）' % m, False)
    print('\nFAILED: %d' % len(fails))
    sys.exit(1)

gate_fn = slice_fn('awards62GateLineHtml')
hint_fn = slice_fn('awards62SeasonHints')
invite_fn = slice_fn('renderAwardInviteHtml')
rep_fn = slice_fn('awards63InviteBitHtml')

# --- N1：兩邊 gap 句都有「今年」，舊無年份寫法清走 ---
chk('N1：邀請函閘句 gap 句（v536 合資格口徑）', '還差 " + st.gapWorks + " 部合資格"' in gate_fn)
chk('N1：邀請函閘句無年份舊寫法清走', '"仲差 " + st.gapWorks' not in src)
chk('N1：季前提示 gap 句（v536 合資格口徑）', '還差 " + sd.gapWorks + " 部合資格"' in hint_fn)
chk('N1：季前提示無年份舊寫法清走', '：仲差 " + sd.gapWorks' not in src)
chk('N1：兩邊 gap 句寫法一致（同一個「還差 N 部合資格 X 作品先夠入圍」句式）',
    gate_fn.count('部合資格') >= 1 and hint_fn.count('部合資格') == 1)

# --- C1：計數規則本身唔郁 ---
count_fn = slice_fn('countYearMediumWraps')
chk('N1：計數繼續按 wrappedDay 曆法年計入嗰屆（跨年唔計，口徑唔郁）',
    'awardsYearFromDay(h.wrappedDay!=null ? h.wrappedDay : h.dayIndex)' in count_fn)
chk('N1：gapWorks 定義唔郁（wrapMin－wraps）',
    'gapWorks: Math.max(0, wrapMin - wraps)' in src)
chk('N1：nominee 分支「今年 N 部…爭獎」（v490 年份指明）',
    '本屆入圍門檻：今年最少要有 " + st.wrapMin' in gate_fn and '你今年有 " + st.wraps' in gate_fn)
chk('N1：角色閘句（v536 合資格口徑）',
    '未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎' in gate_fn)

# --- C2：rep 行按 tier 分流 ---
chk('N2：rep 行按 pack.tier === "gallery" 分流', 'pack.tier === "gallery"' in rep_fn)
chk('N2：gallery 嗰陣寫「入場觀禮」', '入場觀禮' in rep_fn)
chk('N2：nominee／won 照舊寫「爭獎」', '爭獎' in rep_fn)
def strip_comments(s):
    return re.sub(r'/\*.*?\*/', '', s, flags=re.S)


chk('N2：rep 行「爭獎」喺函數內恰好 1 處（淨係非 gallery 分支；註解唔計）',
    strip_comments(rep_fn).count('爭獎') == 1)
chk('N2：fallback 行同樣分流（唔會兜返舊寫法）',
    '入場觀禮' in invite_fn and '爭獎' in invite_fn)
chk('N2：閘句唔再重述代表作（v453 門檻段零「爭獎」；註解唔計）',
    strip_comments(gate_fn).count('爭獎') == 0)
chk('N2：海報＋同屆提名照留（改寫法唔係刪行）',
    'awd63-invite-poster' in rep_fn and '同屆提名' in rep_fn)

# --- v192 殘留：nominee 行改標籤唔改 slate；gallery 唔郁 ---
# v528 J7 (f) 取代殘留：nominee 行改列全晚表（「今晚獎項：」），「你競逐的獎項：」
# 只留做 truth 讀唔到嗰陣嘅後備；「今晚獎項：」字面因此出現兩次（gallery＋nominee）。
chk('殘留：nominee 後備行仲有「你爭嘅獎項」字面', '你競逐的獎項：' in invite_fn)
chk('殘留：gallery 行仲係「今晚獎項」＋（觀禮）全 slate', '今晚獎項：' in invite_fn and '（觀禮）' in invite_fn)
chk('J7：nominee 行改用「今晚獎項」全晚表（讀 awardsTruth525 nightCats）',
    invite_fn.count('今晚獎項：') == 2 and 'awardsTruth525' in invite_fn and 'nightCats' in invite_fn)

# --- 唔郁嘅嘢 ---
chk('唔郁：SAVE key', 'starVolunteer_map_v19w' in src)
chk('唔郁：softRev s107', 'softRev:"s107"' in src)
chk('唔郁：?v=v20a10', 'version:"v20a10"' in src)
WIN8 = ['維港影藝獎揭曉 阿偉 奪演員獎', '影藝獎夜 陳偉翔奪獎成焦點',
        '星河台慶夜 演員獎爆冷由阿偉奪得', '台慶夜 陳偉翔奪獎贏街坊票',
        '星河金碟夜 陳偉翔奪獎跑出', '金碟夜 陳偉翔奪獎 樂壇多把靚聲',
        '維港街招賞 阿偉跑出', '街外一鏡 陳偉翔奪獎贏掌聲']
chk('唔郁：8 款贏獎報紙 headline 逐字對版（v240：5 款改用全名陳偉翔；模板用 {playerName} 代位）',
    all((h in src) or (h.replace('阿偉', '{playerName}') in src) for h in WIN8))

print('\nFAILED: %d' % len(fails) if fails else '\nALL PASS')
sys.exit(1 if fails else 0)
