# v436 UI37 resync：index.html 淨 +7 行（54129→54136）。
# 行號釘（travel114 COUNT/FREE/DEF/WRAPPER、rom159、rom176、tang152、text125、
# gift185/tang171/tang173 總行數與 openLoc DEF）按 difflib 映射重寫，
# 每個錨點內容逐字核實純漂移（old[p-1]==new[n-1] assert 全過）。
# 印章規格斷言（book141/book145/buttons197/book143/handbook156）跟 v436 新規格更新，非漂移。
import difflib, re, subprocess

old = subprocess.check_output(['git', 'show', 'HEAD:index.html']).decode().splitlines()
new = open('index.html').read().splitlines()
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
mp = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1):
            mp[i1 + k + 1] = j1 + k + 1

def M(p):
    n = mp[p]
    assert old[p - 1] == new[n - 1], (p, n)
    return n

# travel114 COUNT_LINES / FREE_LINES / DEF_LINE / WRAPPER_LINE
s = open('tests/test_travel114_static.py').read()
for name in ('FREE_LINES', 'COUNT_LINES'):
    blk = re.search(name + r' = \{(.*?)\n\}', s, re.S).group(1)
    nums = [int(x) for x in re.findall(r'^\s+(\d+),', blk, re.M)]
    newblk = blk
    for n in sorted(nums, reverse=True):
        newblk = re.sub(r'(?m)^(\s+)' + str(n) + r',', r'\g<1>' + str(M(n)) + ',', newblk, count=1)
    s = s.replace(blk, newblk)
s = s.replace('DEF_LINE = 48817', 'DEF_LINE = ' + str(M(48817)))
s = s.replace('WRAPPER_LINE = 34681', 'WRAPPER_LINE = ' + str(M(34681)))
open('tests/test_travel114_static.py', 'w').write(s)

def sub(path, pairs):
    s = open(path).read()
    for a, b in pairs:
        assert a in s, (path, a)
        s = s.replace(a, b, 1)
    open(path, 'w').write(s)

sub('tests/test_rom159_static.py', [
    ('line_has(30723', 'line_has(' + str(M(30723))),
    ('line_has(10631', 'line_has(' + str(M(10631))),
    ('line_has(31649', 'line_has(' + str(M(31649))),
    ('line_has(12900', 'line_has(' + str(M(12900))),
    ('line_has(17615', 'line_has(' + str(M(17615))),
    ('line_has(31504', 'line_has(' + str(M(31504))),
    ('idx_lines[30750]', 'idx_lines[' + str(M(30751) - 1) + ']')])
sub('tests/test_rom176_static.py', [
    ('line(8776)', 'line(' + str(M(8776)) + ')'),
    ('line(17613)', 'line(' + str(M(17613)) + ')'),
    ('line(17613)', 'line(' + str(M(17613)) + ')'),
    ('line(46613)', 'line(' + str(M(46613)) + ')'),
    ('line(46972)', 'line(' + str(M(46972)) + ')'),
    ('line(48670)', 'line(' + str(M(48670)) + ')'),
    ('line(48860)', 'line(' + str(M(48860)) + ')')])
sub('tests/test_tang152_static.py', [
    ('lines()[17542]', 'lines()[' + str(M(17543) - 1) + ']'),
    ('lines()[17667]', 'lines()[' + str(M(17668) - 1) + ']')])
sub('tests/test_text125_static.py', [
    ('[13487]', '[' + str(M(13488) - 1) + ']'),
    ('[13629]', '[' + str(M(13630) - 1) + ']'),
    ('[19445]', '[' + str(M(19446) - 1) + ']'),
    ('currentLine 第 13341 行', 'currentLine 第 ' + str(M(13341)) + ' 行'),
    ('advance 第 13483 行', 'advance 第 ' + str(M(13483)) + ' 行'),
    ('applyFamilySafeToNode 第 19267 行', 'applyFamilySafeToNode 第 ' + str(M(19267)) + ' 行')])
for f in ('tests/test_gift185_static.py', 'tests/test_tang171_static.py', 'tests/test_tang173_static.py'):
    s = open(f).read()
    s = s.replace('54129', '54136').replace('45842', str(M(45842)))
    open(f, 'w').write(s)
for f in ('tests/test_tang171_static.py', 'tests/test_tang173_static.py'):
    sub(f, [('lines[48816]', 'lines[' + str(M(48817) - 1) + ']')])
print('resync436 done')
