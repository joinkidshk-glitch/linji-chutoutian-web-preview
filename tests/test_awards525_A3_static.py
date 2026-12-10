# -*- coding: utf-8 -*-
"""v525 A3 典禮日期框架・靜態測試：
- 請柬：全日期行＋成本行；確認彈窗：出席講明日期＋成本，推辭講明轉播＋冇出席回報。
- 地圖提示：過期分支錨典禮日，唔再「day <= today → 今晚」。
- 日結板：三處呼叫位傳典禮夜例外；dayResHead454 認「今日結算」做已知主標。
- 舞台橫額：awd181-banner 加典禮夜日期。
- 結果報紙：掣「收起報紙」＋「翌日早上」過場。
- 紅線：贏線 0.875、典禮日計算、播出條件、報紙 publishDay（典禮日＋1）唔郁。
用法：python3 tests/test_awards525_A3_static.py [path-to-index.html]
"""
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


invite_fn = slice_fn('renderAwardInviteHtml')
present_invite_fn = slice_fn('presentAwardInvite')
present_result_fn = slice_fn('presentAwardResult')
mapcue_fn = slice_fn('awards213MapCue213')
play_fn = slice_fn('awards62PlayCeremony')
head_fn = slice_fn('dayResHead454')

# ---- 1. 新 helpers 在位 ----
chk('1：awards525FullDateLabel525 在位', 'function awards525FullDateLabel525(' in src)
chk('1：awards525CeremonyTonight213 在位', 'function awards525CeremonyTonight213(' in src)
chk('1：awards525TonightCue213 在位', 'function awards525TonightCue213(' in src)

# ---- 2. 請柬＋確認 ----
chk('2：請柬日期行連年份＋晚上，收工後舉行',
    'awards525FullDateLabel525(pack.ceremonyDay213)}晚上，收工後舉行。' in invite_fn)
chk('2：請柬成本行（出席不佔日間行程，不收費；典禮日照常工作，收工後出席。）',
    '出席不佔日間行程，不收費；典禮日照常工作，收工後出席。' in invite_fn)
chk('2：請柬唔再寫含糊「當晚」（典禮於當晚收工後舉行 消失）',
    '典禮於當晚收工後舉行' not in invite_fn)
chk('2：出席確認講明日期＋成本',
    '晚上收工後舉行。出席不佔日間行程，不收費。' in present_invite_fn)
chk('2：推辭確認講明轉播＋冇出席回報＋結果照常公布',
    '推辭後改看電視轉播，沒有出席回報；入圍與得獎結果照常公布。' in present_invite_fn)
chk('2：確認唔再寫「典禮將於典禮日晚上舉行」／「典禮當晚不會親身出席」',
    '典禮將於典禮日晚上舉行' not in present_invite_fn and '典禮當晚不會親身出席' not in present_invite_fn)

# ---- 3. 地圖提示 ----
chk('3：過期分支錨典禮日（典禮夜：＋晚上）',
    '典禮夜：' in mapcue_fn and '晚上）' in mapcue_fn)
chk('3：唔再「day <= today → 今晚」（過期扮今晚 消失）',
    'if(day <= today) return "今晚："' not in mapcue_fn)
chk('3：典禮日之前寫明晚上（已預約＋晚上）', '已預約：' in mapcue_fn and '晚上）' in mapcue_fn)

# ---- 4. 日結板例外 ----
chk('4：三處日結日期行傳典禮夜例外',
    src.count('awards525CeremonyTonight213()') >= 4)
chk('4：dayResHead454 認「今日結算」做已知主標',
    'parts[0]==="今日結算"' in head_fn)
chk('4：dayResDateLine396 第三參數出「今日結算」',
    '"今日結算"' in slice_fn('dayResDateLine396'))
chk('4：日結板今晚提示改經 awards525TonightCue213',
    'awards525TonightCue213()' in src and 'awardCue218' in src)

# ---- 5. 舞台橫額＋結果報紙 ----
chk('5：舞台橫額加典禮夜日期（awd181BannerDate525＋晚上）',
    'awd181BannerDate525' in play_fn and '"晚上"' in play_fn)
chk('5：結果掣改「收起報紙」，唔再「收下這晚」',
    '收起報紙' in present_result_fn and '收下這晚' not in present_result_fn)
chk('5：結果報紙之前有「翌日早上」過場',
    '翌日早上' in present_result_fn)

# ---- 紅線 ----
chk('X：贏線 0.875 唔郁', 'AWARDS62_WIN_LINE = 0.875' in src)
chk('X：典禮日＝季節首日計算唔郁', 'function awards213CeremonyDay(' in src)
chk('X：播出條件（典禮日未完唔播）唔郁',
    'if((b.ceremonyDay|0) >= today) return null' in slice_fn('awards213DueBooked'))
chk('X：報紙日期＝典禮日＋1 唔郁',
    'paperDay214' in slice_fn('renderAwardResultHtml'))
chk('X：SAVE key 唔郁', src.count('starVolunteer_map_v19w') == 10)

print()
if fails:
    print('FAILED: %d' % len(fails))
    sys.exit(1)
print('ALL PASS')
