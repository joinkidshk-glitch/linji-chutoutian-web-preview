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
ok('B-S3：掣唔係 button（掣數維持 117）', html.count('<button') == 117)  # v528 合併修正：J7 加 2 個 <button> 字面（115→117：作品牆「得獎」篩選掣 wonChip528＋典禮揭曉行多一粒掣）；J8 掣本身係 span，唔佔數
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

sys.exit(1 if fails else 0)
