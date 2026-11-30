# v438 UI39 resync：index.html 淨 +37 行（54161→54198；CSS +34＠L8298 後、planScrollHint +3＠L24296 後）。
# 行號釘按 difflib 映射重寫，錨點內容逐字核實純漂移；文案規格斷言跟 v438 合約條款收短更新。
# 執行記錄：resync 後逐個直接跑受影響測試全 PASS（見 NOTES）。
from pathlib import Path
R=Path('/home/hatch/workspace/linji-work438')
def sub(path, pairs):
    p=R/path; s=p.read_text(); orig=s
    for a,b in pairs:
        if a not in s: raise SystemExit(f'MISS {path}: {a[:80]}')
        s=s.replace(a,b,1)
    p.write_text(s); print('OK',path)
for f in ['tests/test_gift185_static.py','tests/test_tang171_static.py','tests/test_tang173_static.py']:
    sub(f,[('== 54161','== 54198')])
for f in ['tests/test_tang171_static.py','tests/test_tang173_static.py']:
    sub(f,[('lines[48862]','lines[48899]')])
sub('tests/test_rom159_static.py',[
 ('line_has(30769,','line_has(30806,'),('line_has(10673,','line_has(10707,'),('line_has(31695,','line_has(31732,'),('line_has(12942,','line_has(12976,'),('line_has(17657,','line_has(17691,'),('line_has(31550,','line_has(31587,'),('idx_lines[30796]','idx_lines[30833]')])
sub('tests/test_rom176_static.py',[
 ('line(8818)','line(8852)'),('line(17655)','line(17689)'),('line(46659)','line(46696)'),('line(47018)','line(47055)'),('line(48716)','line(48753)'),('line(48906)','line(48943)')])
sub('tests/test_tang152_static.py',[('lines()[17584]','lines()[17618]'),('lines()[17709]','lines()[17743]')])
sub('tests/test_text125_static.py',[
 ('ls[13529]','ls[13563]'),('currentLine 第 13530 行','currentLine 第 13564 行'),('ls[13671]','ls[13705]'),('advance 第 13672 行','advance 第 13706 行'),('ls[19487]','ls[19521]'),('applyFamilySafeToNode 第 19487 行','applyFamilySafeToNode 第 19521 行')])
# travel114: COUNT/FREE/DEF/WRAPPER numeric sets shift by segment
p=R/'tests/test_travel114_static.py'; s=p.read_text()
import re
def shift(n): return n+34 if n<24296 else n+37
for name in ['COUNT_LINES','FREE_LINES']:
    m=re.search(name+r' = \{(.*?)\n\}',s,re.S); block=m.group(1)
    nb=re.sub(r'\b(\d{4,5})\b',lambda x:str(shift(int(x.group(1)))),block)
    s=s[:m.start(1)]+nb+s[m.end(1):]
s=s.replace('DEF_LINE = 48863','DEF_LINE = 48900').replace('WRAPPER_LINE = 34727','WRAPPER_LINE = 34764')
p.write_text(s); print('OK travel')
# contract wording spec updates
sub('tests/test_s30text115_static.py',[("'餘額於殺青後收取' in b and '獲聘後即收' in b and '佔片酬三成，計入總額' in b","'餘額殺青後收取' in b and '獲聘後即收' in b and '簽約金佔片酬三成，獲聘後即收' in b")])
sub('tests/test_v425_static.py',[('"簽約金佔片酬三成，計入總額，獲聘後即收" in html','"簽約金佔片酬三成，獲聘後即收" in html')])
sub('tests/test_v426_static.py',[
 ("'片酬按目前條件估算，獲聘後以合約所列片酬為準' in html and '餘額於殺青後收取' in html","'片酬按目前條件估算，獲聘後以合約為準' in html and '餘額殺青後收取' in html"),
 ("html.count('簽約金佔片酬三成，計入總額，獲聘後即收') == 1","html.count('簽約金佔片酬三成，獲聘後即收') == 1")])
sub('tests/test_v427_static.py',[
 ("html.count('簽約金佔片酬三成，計入總額，獲聘後即收') == 1","html.count('簽約金佔片酬三成，獲聘後即收') == 1"),
 ('<span class="nowrap426">餘額於殺青後收取</span>','<span class="nowrap426">餘額殺青後收取</span>')])
