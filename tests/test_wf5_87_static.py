# v20a87 WF5 static 測試：紀律釘（SAVE/softRev/?v=、pack JSON 冇直改）＋修復標記在場。
import hashlib
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASE = os.path.expanduser("~/workspace/linji-work86")
idx = open(os.path.join(ROOT, "index.html"), encoding="utf8").read()
fails = []


def ok(name, cond):
    if not cond:
        fails.append(name)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


# 紀律：SAVE key / softRev / ?v= 不變
ok("SAVE key", "starVolunteer_map_v19w" in idx)
ok("softRev s107", '"s107"' in idx or "'s107'" in idx or "s107" in idx)
ok("?v= v20a10", "v20a10" in idx)

# F2 標記
ok("enc87StoryFlag 定義", "function enc87StoryFlag" in idx)
ok("ching_after_train 用新讀法", 'enc87StoryFlag("flag_vocal_train")' in idx)
ok("ching_after_polish 用新讀法", 'enc87StoryFlag("flag_vocal_polish")' in idx)
ok("舊死讀法已清除", "!!(S.flags||{}).flag_vocal_train" not in idx and "!!(S.flags||{}).flag_vocal_polish" not in idx)
ok("chai_repay 用新讀法", 'enc87StoryFlag("flag_side_film")' in idx)

# F1 標記
ok("getFlag alias 註記", "前綴 alias" in idx)

# F3 標記（v525 B3：頁首改行 storyHeaderFact525 單一來源；舊 eraTag／when／seed 季節邏輯已刪）
ok("storyHeaderFact525 單一來源", "function storyHeaderFact525" in idx)
ok("LIVE 唔讀 eraTag", "唔再讀 eraTag" in idx)
ok("soft 路徑同一來源", "soft 路徑同步" in idx)
ok("舊 soft helper 已刪", "function spSoftLane" not in idx and "function spSoftSeasonChar" not in idx and "function dualMeetChromePrefersSeed" not in idx)
ok("selfCheck 驗感情線分類", '"感情線 · 林曉晴"' in idx)

# 變體覆寫標記＋call site
ok("WF5 覆寫表", "const WF5_VARIANT_OVERRIDES87" in idx)
ok("WF5 apply", "function applyVariantWf5Overrides87" in idx)
ok("WF5 call site", "applyVariantWf5Overrides87(dualMock)" in idx)  # v20a358：DengLine mock 已刪，呼叫只剩 dualMock

# pack JSON 冇直改（同 v86 出貨副本逐檔 sha 對照）
# v157 豁免（已拍板，窄化）：story_detail_c1_to_c17.json 只准 nodes[0-4] 改動
# （N1–N5 重寫，v157 brief＋SCOUT §3.1）；此處改為對照 nodes[5:] sha，證明死版
# N6–N17 一字唔郁；其餘 7 檔仍逐檔全檔 sha 對照。
import json
def sha_nodes_tail(p):
    try:
        nodes = json.loads(open(p, encoding="utf-8").read()).get("nodes", [])
        return hashlib.sha256(json.dumps(nodes[5:], sort_keys=True,
                                         ensure_ascii=False).encode("utf-8")).hexdigest()
    except Exception:
        return None

packs = [
    "content/MOCK_STORY_DENG_LINE_MEET_SOFT_v1.1.json",
    "content/MOCK_STORY_DENG_LINE_PUSH_SOFT_v1.json",
    "content/MOCK_STORY_DUAL_MEET_THICKEN_SOFT_v1.json",
    "content/story_detail_romance_vera_hiu_choi.json",
    "content/story_detail_romance_lan_xu.json",
    "content/story_detail_romance_tang.json",
    "content/story_detail_rival_mentor.json",
]
# v151 例外：兩檔 DENG mock 准許刪走 guanHaimeiUpgradeForbidden 一行（名禁令退役）；
# 驗法：BASE 版刪走呢行之後要同現版逐字相同（唔係任意改）；其餘五檔照舊逐檔 sha 對照。
V151_FLAG_LINE = '    "guanHaimeiUpgradeForbidden": true,\n'
V151_PACKS = {
    "content/MOCK_STORY_DENG_LINE_MEET_SOFT_v1.1.json",
    "content/MOCK_STORY_DENG_LINE_PUSH_SOFT_v1.json",
}
for p in packs:
    if p in V151_PACKS:
        base_txt = open(os.path.join(BASE, p), encoding="utf8").read()
        cur_txt = open(os.path.join(ROOT, p), encoding="utf8").read()
        ok("pack v151 只刪禁令 flag: " + p, base_txt.replace(V151_FLAG_LINE, "") == cur_txt)
    else:
        ok("pack 冇直改: " + p, sha(os.path.join(ROOT, p)) == sha(os.path.join(BASE, p)))
# v20a210：ROOT 檔已改名做 story_detail_n1_to_n17.json（BASE 係 v86 凍結副本，舊名不變）。
# 注意：呢個尾段對照喺 v210 之後就算 BASE 喺度都唔會過——nodes[5:] 經純改名（79 行逐行核實只係 C<n>→N<m>），
# 要過就要先將 BASE 尾段按對照表映射再對照；BASE 目錄本身已唔存在（本機已刪），呢個測試喺基線已經係穩定 FAIL，唔喺呢票修。
ok("pack 只改 nodes[0-4]: content/story_detail_n1_to_n17.json",
   sha_nodes_tail(os.path.join(ROOT, "content/story_detail_n1_to_n17.json"))
   == sha_nodes_tail(os.path.join(BASE, "content/story_detail_c1_to_c17.json")))

# 審計腳本留底
ok("審計腳本存在", os.path.exists(os.path.join(ROOT, "tests", "audit_wf5.js")))

print("test_wf5_87_static: " + ("FAIL " + str(fails) if fails else "PASS"))
sys.exit(1 if fails else 0)
