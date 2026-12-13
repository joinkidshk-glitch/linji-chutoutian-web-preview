# v535 resync：index.html 淨 +103 行（59582→59685；五項 P1）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa535/resync535.py。
# v528 J8：回顧收口＋病倒交代（B-S3／B-K3／B-K4）靜態測試
# 用法：python3 tests/test_j8_528_static.py [path-to-index.html]
import sys, pathlib
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / 'index.html'
html = p.read_text(encoding='utf-8')
fails = []
def ok(name, cond):
    print(('PASS' if cond else 'FAIL') + ' ' + name)
    if not cond:
        fails.append(name)

# B-S3：殼頂常駐「重睇結局總結」掣（span，唔佔 button 數）＋結局後預設回憶頁
ok('B-S3：殼頂重睇掣 span 存在', 'id="ending410-review528"' in html and '重睇結局總結' in html)
ok('B-S3：掣唔係 button（掣數維持 118）', html.count('<button') == 118)  # v528 合併修正：J7 加 2 個 <button> 字面（115→117：作品牆「得獎」篩選掣 wonChip528＋典禮揭曉行多一粒掣）；J8 掣本身係 span，唔佔數
ok('B-S3：enterHome 已結局先示掣', 'rb528.hidden=!S.ending410' in html)
ok('B-S3：掣撳落去開結局總結', 'showEndingSummary410()' in html)
ok('B-S3：結局後預設回憶頁', '(S.ending410 ? "memory" : "plan")' in html)
ok('B-S3：剪報重睇卡未郁', 'ending410-review-btn' in html)
# B-K3：病程進度行（標題＋病癒句唔郁）
ok('B-K3：病程進度行', '病程進度：第 ${dayNo}／共 ${c.sick.days} 日，尚有 ${c.sick.to - today} 日' in html)
ok('B-K3：病倒標題未郁', '病倒休養（第 ${dayNo} 日）' in html)
ok('B-K3：病癒收束句未郁', '病咗 ${c.sick.days} 日，總算退燒企得返起身' in html)
# B-K4：週結算紙病假行（C3 尚餘行未郁）
ok('B-K4：週結算紙病假行', '病假休養</span><span>${n528} 日</span>' in html)
ok('B-K4：C3 尚餘行未郁', '病假尚餘 ${f525.remaining} 日' in html)
# 紅線：病假判定／加速邏輯／治療費唔郁
ok('紅線：conseq61ResolveSickDay 判定未郁', 'function conseq61ResolveSickDay(id){' in html)
ok('紅線：加速匯總函數未郁', 'function flushWeekAccelSummary(' in html)

# v532 F7／印章／N14 副題：重睇掣折行唔擠備忘紙；已殺青印唔拉滿；副題 max-height 包 padding
ok('v532 F7：memo 列可折行', '.memo141-row{ display:flex; flex-wrap:wrap;' in html)
ok('v532 F7：重睇掣獨佔下一行', '#ending410-review528{' in html and 'flex:0 0 100%' in html)
ok('v532 印章：已殺青印 align-self 收闊', '.wrap-stamp369{' in html and 'align-self:flex-start' in html)
ok('v532 N14：開場副題兩行唔裁', 'max-height:calc(2.7em + 21px)' in html)
ok('v532 N14：抉擇副題兩行唔裁', 'max-height:calc(2.6em + 21px)' in html)

sys.exit(1 if fails else 0)
