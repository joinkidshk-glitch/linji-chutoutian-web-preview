#!/usr/bin/env python3
"""v528 J3 resync：index.html 淨 +24 行（CSS +6 @L746／頭註解 +1／poster59Path +2／
worksJobsOpen528 +2／W2 註腳 +6／renderWorksPane +7）令 11 檔測試嘅行號釘漂移，
另 3 檔舊約束斷言（gig229／newspaper214／menu72）要按 J3 新約束改。

做法（跟 qa527/resync527_final.py）：base main 14703643（59,166 行）vs 現版
（59,190 行）difflib 對位求真行，內容逐字相同先寫；寫檔用單次掃描 dict 查表，
唔逐對 re.sub（AGENTS.md v160／v162 教訓）。
用法：python3 qa528-j3/resync528_j3.py [--write]（預設 dry-run 只印對位表）。
"""
import difflib
import re
import subprocess
import sys

ROOT = "/home/hatch/workspace/linji-work528-j3"
BASE_REF = "14703643"


def load_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def main():
    write = "--write" in sys.argv
    base = subprocess.run(
        ["git", "-C", "/home/hatch/workspace/linji-repo", "show",
         BASE_REF + ":index.html"],
        capture_output=True, text=True, check=True).stdout.split("\n")
    new = load_lines(ROOT + "/index.html")
    print(f"base {len(base)} 行 / new {len(new)} 行（淨 {len(new) - len(base):+d}）")
    sm = difflib.SequenceMatcher(None, base, new, autojunk=False)
    mapping = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                mapping[i1 + k + 1] = j1 + k + 1  # 1-based
    # 錨點：舊 1-based 行 → 預期新行（按插入分佈算，difflib 核實）
    anchors = {
        # travel114 COUNT／FREE／DEF／WRAPPER
        "t114_count": [20927, 25232, 25350, 28437, 29946, 31070, 31073, 31104,
                       38003, 57432, 57670, 57838, 57859],
        "t114_free": [10777, 10778, 12407, 19724, 19725, 19737, 19738, 19749,
                      19750, 19845, 33763, 35248, 35249, 35358, 37763, 37796,
                      51035, 51172, 51271, 51476, 51516, 51591, 51593, 51596,
                      51623, 52432, 52453, 53321, 53403, 53467, 53468, 53835,
                      53865, 53902, 54066, 54071, 55279, 57143, 57284, 57285,
                      57322, 57323, 57375, 58418],
        "t114_def": [53523],
        "t114_wrapper": [38753],
        "text125": [15383, 15700, 22249],
        "tang152": [20204, 20393],
        "tang171_def": [53523],
        "tang173_def": [53523],
        "tang173_5512": [5512],
        "rom159": [34615, 12431, 35603, 14888, 20340, 35458, 34643],
        "rom176": [10516, 20338, 51280, 51634, 53358, 53573],
    }
    # 預期漂移：舊行 <747：+0；747–21240：+6；21241–21252：+7；21253–21375：+9；
    # 21376–21400：+11；21401–21411：+17；>=21412：+24
    def expected(old):
        if old < 747:
            return old
        if old <= 21240:
            return old + 6
        if old <= 21252:
            return old + 7
        if old <= 21375:
            return old + 9
        if old <= 21400:
            return old + 11
        if old <= 21411:
            return old + 17
        return old + 24
    bad = []
    for grp, olds in anchors.items():
        for old in olds:
            got = mapping.get(old)
            exp = expected(old)
            ok = got == exp and base[old - 1] == new[got - 1]
            print(f"{grp:14s} {old:6d} -> {got} (預期 {exp}) "
                  f"{'OK' if ok else 'MISMATCH: ' + repr(base[old-1][:60]) + ' vs ' + repr(new[got-1][:60] if got else None)}")
            if not ok:
                bad.append((grp, old, got, exp))
    print(f"錨點 {sum(len(v) for v in anchors.values())} 個，mismatch {len(bad)} 個")
    if bad:
        print("有 mismatch，唔寫檔")
        return 1
    if not write:
        print("dry-run 完成，加 --write 先寫檔")
        return 0

    # ---- 寫檔：每檔單次掃描 dict 查表（key → (new, 預期出現次數)） ----
    def apply(path, mapping, notes=None):
        with open(path, encoding="utf-8") as f:
            src = f.read()
        # 逐 key 冪等：舊 key 唔見＋新值在位＝呢條已寫過，跳過；舊 key 在位先計數換
        live = {}
        for k, (v, want) in mapping.items():
            if k not in src:
                if v in src:
                    print(f"  跳過已寫 {k!r}（{path}）")
                    continue
                raise SystemExit(f"{path}: {k!r} 唔見，新值亦唔在，停")
            live[k] = (v, want)
        if not live and not notes:
            print("已寫過，跳過", path)
            return
        if live:
            keys = sorted(live, key=len, reverse=True)
            pat = re.compile("|".join(re.escape(k) for k in keys))
            counts = {k: 0 for k in keys}

            def sub(m):
                k = m.group(0)
                counts[k] += 1
                return live[k][0]
            out = pat.sub(sub, src)
            for k, (v, want) in live.items():
                if counts[k] != want:
                    raise SystemExit(f"{path}: {k!r} 出現 {counts[k]} 次，預期 {want} 次，停")
        else:
            out = src
        if notes:
            with open(path, "w", encoding="utf-8") as f:
                f.write(out)
            # 第二 pass：註解追加（key 係寫檔後嘅新文字；逐 key 冪等）
            with open(path, encoding="utf-8") as f:
                src2 = f.read()
            live2 = {}
            for k, (v, want) in notes.items():
                if k not in src2:
                    if v in src2:
                        continue
                    raise SystemExit(f"{path}: 註解 {k!r} 唔見，新值亦唔在，停")
                live2[k] = (v, want)
            if live2:
                keys2 = sorted(live2, key=len, reverse=True)
                pat2 = re.compile("|".join(re.escape(k) for k in keys2))
                counts2 = {k: 0 for k in keys2}

                def sub2(m):
                    k = m.group(0)
                    counts2[k] += 1
                    return live2[k][0]
                out2 = pat2.sub(sub2, src2)
                for k, (v, want) in live2.items():
                    if counts2[k] != want:
                        raise SystemExit(f"{path}: 註解 {k!r} 出現 {counts2[k]} 次，預期 {want} 次，停")
                with open(path, "w", encoding="utf-8") as f:
                    f.write(out2)
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(out)
        print("已寫", path)

    t = ROOT + "/tests/"
    # travel114：成個 set 字面換（新值按 difflib 映射排好）
    free_new = ("{10783, 10784, 12413, 19730, 19731, 19743, 19744, 19755, 19756, "
                "19851, 33787, 35272, 35273, 35382, 37787, 37820, 51059, 51196, "
                "51295, 51500, 51540, 51615, 51617, 51620, 51647, 52456, 52477, "
                "53345, 53427, 53491, 53492, 53859, 53889, 53926, 54090, 54095, "
                "55303, 57167, 57308, 57309, 57346, 57347, 57399, 58442}")
    count_new = ("{20933, 25256, 25374, 28461, 29970, 31094, 31097, 31128, 38027, "
                 "57456, 57694, 57862, 57883}")
    free_old = ("{10777, 10778, 12407, 19724, 19725, 19737, 19738, 19749, 19750, "
                "19845, 33763, 35248, 35249, 35358, 37763, 37796, 51035, 51172, "
                "51271, 51476, 51516, 51591, 51593, 51596, 51623, 52432, 52453, "
                "53321, 53403, 53467, 53468, 53835, 53865, 53902, 54066, 54071, "
                "55279, 57143, 57284, 57285, 57322, 57323, 57375, 58418}")
    count_old = ("{20927, 25232, 25350, 28437, 29946, 31070, 31073, 31104, 38003, "
                 "57432, 57670, 57838, 57859}")
    apply(t + "test_travel114_static.py", {
        free_old: (free_new, 1),
        count_old: (count_new, 1),
        "DEF_LINE = 53523": ("DEF_LINE = 53547", 1),
        "WRAPPER_LINE = 38753": ("WRAPPER_LINE = 38777", 1),
    }, notes={
        "純漂移（<22384 唔郁；32711–36674 各 +57；49769 起各 +69）  # v525 B3 resync：difflib 映射，內容逐字相同，純漂移；v525 B4 resync：淨 +17 行（<15326 唔郁，其餘各 +17），內容逐字相同，純漂移；＋v527 H1 +19（插入點之後 31 項各 +19，之前 13 項唔郁）":
            ("純漂移（<22384 唔郁；32711–36674 各 +57；49769 起各 +69）  # v525 B3 resync：difflib 映射，內容逐字相同，純漂移；v525 B4 resync：淨 +17 行（<15326 唔郁，其餘各 +17），內容逐字相同，純漂移；＋v527 H1 +19（插入點之後 31 項各 +19，之前 13 項唔郁）；＋v528 J3 +24（difflib 對位，見 qa528-j3/resync528_j3.py）", 1),
    })
    # text125：ls[] 索引＋訊息行號
    apply(t + "test_text125_static.py", {
        "FALLBACK not in ls[15382]": ("FALLBACK not in ls[15388]", 1),
        "FALLBACK not in ls[15699]": ("FALLBACK not in ls[15705]", 1),
        "'if(typeof b.text === \"string\" && b.text){' not in ls[22248]": ("'if(typeof b.text === \"string\" && b.text){' not in ls[22272]", 1),
        "第 15383 行": ("第 15389 行", 1),
        "第 15700 行": ("第 15706 行", 1),
        "第 22249 行": ("第 22273 行", 1),
    })
    # tang152：lines()[] 索引（0-based → 舊 1-based 20204／20393）
    apply(t + "test_tang152_static.py", {
        "lines()[20203]": ("lines()[20209]", 1),
        "lines()[20392]": ("lines()[20398]", 1),
    })
    # tang171：DEF＋總行數鏈
    apply(t + "test_tang171_static.py", {
        "lines[53522]": ("lines[53546]", 1),
        "總行數 59166": ("總行數 59190", 1),
        "＋v527 G4 +96）', src.count('\\n') == 59166)":
            ("＋v527 G4 +96＋v528 J3 +24）', src.count('\\n') == 59190)", 1),
    })
    # tang173：DEF＋L5356 釘（lines[5511] ×5）＋總行數鏈
    apply(t + "test_tang173_static.py", {
        "lines[53522]": ("lines[53546]", 1),
        "lines[5511]": ("lines[5517]", 8),
        "總行數 59166": ("總行數 59190", 1),
        "＋v527 G4 +96）', src.count('\\n') == 59166)":
            ("＋v527 G4 +96＋v528 J3 +24）', src.count('\\n') == 59190)", 1),
    })
    # gift185：總行數鏈
    apply(t + "test_gift185_static.py", {
        "總行數 59166": ("總行數 59190", 1),
        "＋v527 G4 +96）', html.count(\"\\n\") == 59166)":
            ("＋v527 G4 +96＋v528 J3 +24）', html.count(\"\\n\") == 59190)", 1),
    })
    # rom159：line_has 釘
    apply(t + "test_rom159_static.py", {
        "line_has(34615,": ("line_has(34639,", 1),
        "line_has(12431,": ("line_has(12437,", 1),
        "line_has(35603,": ("line_has(35627,", 1),
        "line_has(14888,": ("line_has(14894,", 1),
        "line_has(20340,": ("line_has(20346,", 1),
        "line_has(35458,": ("line_has(35482,", 1),
        "idx_lines[34642]": ("idx_lines[34666]", 1),
    })
    # rom176：line() 釘
    apply(t + "test_rom176_static.py", {
        "line(10516)": ("line(10522)", 1),
        "line(20338)": ("line(20344)", 2),
        "line(51280)": ("line(51304)", 1),
        "line(51634)": ("line(51658)", 1),
        "line(53358)": ("line(53382)", 1),
        "line(53573)": ("line(53597)", 1),
    })
    # gig229 A9：B3 stub 斷言 → J3 接線斷言
    apply(t + "test_gig229_press94_advice.js", {
        r"""ok('A9_poster59Path_stub_empty', /function poster59Path\(gigId\)\{\s*\/\*[\s\S]*?\*\/\s*return "";\s*\}/.test(html), 'B3 stub 未恢復（D-12 出圖批先恢復）為預期');""":
            ("ok('A9_poster59Path_file_path', html.includes('return \"assets/posters/poster-\" + gigId + \".webp\";') && /function poster59Path\\(gigId\\)\\{/.test(html), 'J3：poster59Path 接檔案路徑（assets/posters/poster-<gigId>.webp）');", 1),
        "//   保留海報位。B3 將 poster59Path 轉咗 stub（回 \"\"，D-12 出圖批先恢復）——呢批唔恢復海報圖。":
            ("//   保留海報位。v528 J3 將 poster59Path 接檔案路徑（assets/posters/poster-<gigId>.webp）；檔未出靠 onerror 降級，唔出破圖。", 1),
    })
    # newspaper214 B／D：B3「一律 null／無 key」→ J3 路徑＋註冊
    apply(t + "test_newspaper214_wrap_logic.js", {
        "ok('B08_B3_anon_no_photo_yet', !!n3 && n3.imgKey==='', n3 && JSON.stringify(n3.imgKey));":
            ("ok('B08_J3_anon_poster_key', !!n3 && n3.imgKey==='np214_poster_1991_film_110', n3 && JSON.stringify(n3.imgKey));", 1),
        "ok('B09_named_no_poster_no_img', !!n4 && n4.imgKey==='', n4 && JSON.stringify(n4.imgKey));":
            ("ok('B09_J3_named_poster_key', !!n4 && n4.imgKey==='np214_poster_1992_rec_107', n4 && JSON.stringify(n4.imgKey));", 1),
        "ok('B10_B3_named_no_poster_yet', !!n1 && n1.imgKey==='', n1 && JSON.stringify(n1.imgKey));":
            ("ok('B10_J3_named_poster_key', !!n1 && n1.imgKey==='np214_poster_1991_film_109', n1 && JSON.stringify(n1.imgKey));", 1),
        "ok('D01_B3_no_poster_yet', p1===null, p1 && JSON.stringify(p1));":
            ("ok('D01_J3_poster_key_src', !!p1 && p1.key==='np214_poster_1991_film_109' && p1.src==='assets/posters/poster-gig_1991_film_109.webp', p1 && JSON.stringify(p1));", 1),
        "ok('D02_B3_no_key_registered', NEWS82_IMGS['np214_poster_1991_film_109']===undefined);":
            ("ok('D02_J3_key_registered_path', NEWS82_IMGS['np214_poster_1991_film_109']==='assets/posters/poster-gig_1991_film_109.webp');", 1),
        "ok('D03_B3_old_poster59_slot_also_null', np214WrapPoster214('gig_1991_film_110')===null);":
            ("ok('D03_J3_old_poster59_slot_now_path', (()=>{const p=np214WrapPoster214('gig_1991_film_110'); return !!p && p.key==='np214_poster_1991_film_110' && p.src==='assets/posters/poster-gig_1991_film_110.webp';})());", 1),
        "ok('D04_no_poster_null', np214WrapPoster214('gig_1990_ad_112')===null && np214WrapPoster214('gig_no_such')===null && np214WrapPoster214('')===null && np214WrapPoster214(null)===null);":
            ("ok('D04_J3_invalid_id_null_only', np214WrapPoster214('gig_1990_ad_112')!==null && np214WrapPoster214('gig_no_such')!==null && np214WrapPoster214('')===null && np214WrapPoster214(null)===null);", 1),
        "ok('D05_no_key_collision', NEWS82_IMGS.E1==='data:image/webp;base64,FAKEE1' && NEWS82_IMGS['np214_poster_1991_film_109']===undefined);":
            ("ok('D05_no_key_collision', NEWS82_IMGS.E1==='data:image/webp;base64,FAKEE1' && NEWS82_IMGS['np214_poster_1991_film_109']==='assets/posters/poster-gig_1991_film_109.webp');", 1),
        "// ---- (d) 海報 helper（B3 中期：poster59Path stub → 一律 null，D-12 先恢復） ----":
            ("// ---- (d) 海報 helper（v528 J3：poster59Path 接檔案路徑 → 回 {key, src}，key 註冊入 NEWS82_IMGS；無效 id 先回 null） ----", 1),
    })
    # menu72：窗口 900→2000（J3 加咗 <details> 包拍攝簿，導航綁定推後）
    apply(t + "test_menu72_static.py", {
        "rw = src[i_rw:i_rw + 900] if i_rw >= 0 else ''":
            ("rw = src[i_rw:i_rw + 2000] if i_rw >= 0 else ''  # v528 J3：renderWorksPane 加咗 <details class=\"works-jobs528\"> 包拍攝簿（＋7 行），導航綁定推後，窗口 900→2000（檢查原意不變）", 1),
    })
    print("全部寫檔完成")
    return 0


if __name__ == "__main__":
    sys.exit(main())
