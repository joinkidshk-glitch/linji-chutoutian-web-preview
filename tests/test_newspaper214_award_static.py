# -*- coding: utf-8 -*-
"""v20a214 NP214 頒獎結果卡報紙版式・靜態測試：接線完整 + 術語掃蕩 + 硬守衛冇俾人郁。
- renderAwardResultHtml 行 v11 報紙版式（維港日報、日期＝典禮日＋1、兩版、得主相、版尾），唔再係票根式卡片
- ★統一：awards63FellowsHtml 得主標記由 🏆 金底 chip 改做 ★＋「★為得主」圖例（報紙／頒獎結果路徑）
- 相片：兩張 webp 灰階細檔喺 assets/story/newspaper/；晨報 enqueueNewspaperFromAward 傳 imgKey
- 術語：RW-7 起「碟市／臨記席」唔可以再喺 EXACT key／玩家面字串出現，只可以留喺 /* */ 註解（T07/T08 會攞走註解再掃）；
  「夜半靈異主題曲主唱」v20a243 已隨 TEXTFIX55_GIG_SUB 一併刪除，唔可以出現喺 index.html 任何位置
- presentAwardResult 唔再叫 toast；「收起報紙」＋awardSheet 保留；結果報紙之前有「翌日早上」過場（v525 A3）
- 舊守衛：SAVE key／?v=／softRev 不變；content/*.json 冇改過；enqueueNewspaperFromWrap／press94* 唔郁
反證：pristine main f58f19c 冇 np214AwardPhoto214／冇 np214- 版式 → FAIL。
用法：python3 tests/test_newspaper214_award_static.py [path-to-index.html]
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index.html')
html = open(path, encoding='utf-8').read()
fails = []
def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

def seg(start, end=None):
    i = html.find(start)
    if i < 0:
        return ''
    try:
        j = html.index(end, i) if end else len(html)
    except ValueError:
        j = min(len(html), i + 30000)
    return html[i:j]

def strip_comments(s):
    return re.sub(r'/\*.*?\*/', '', s, flags=re.S)

def remove_const(name):
    """攞走 const <name> = {...};／[...]; 成個陳述（brace-counting，唔計字串入面嘅括號）。"""
    i = html.find('const ' + name + ' =')
    if i < 0:
        return html
    depth = 0; started = False; instr = None; esc = False
    for k in range(i, len(html)):
        ch = html[k]
        if instr:
            if esc: esc = False
            elif ch == '\\': esc = True
            elif ch == instr: instr = None
            continue
        if ch in '"\'`': instr = ch; continue
        if ch in '{[':
            depth += 1; started = True
        elif ch in '}]':
            depth -= 1
            if started and depth == 0:
                return html[:i] + html[k+2:]
    return html

# ---- (1) renderAwardResultHtml 報紙版式 ----
fn = seg('function renderAwardResultHtml(', 'function presentAwardResult(')
fn_nc = strip_comments(fn)
ok('R01_award_result_fn', 'function renderAwardResultHtml(' in html)
ok('R02_masthead_214', '維港日報' in fn and 'np214-masthead' in fn)
ok('R03_headline_dek', 'np214-headline' in fn and 'np214-dek' in fn and 'press.headline' in fn)
ok('R04_date_plus_one', 'pack.dayIndex' in fn and 'fmtNewspaperDate(paperDay214)' in fn)
ok('R05_two_columns', 'np214-body2' in fn and 'np214-sidebar' in fn)
ok('R06_photo_wired', 'np214AwardPhoto214' in fn and 'np214-photowrap' in fn)
ok('R07_two_pages', 'data-np214-page="1"' in fn and 'data-np214-page="2"' in fn)
ok('R08_factbox', 'np214-factbox' in fn)
ok('R09_no_ticket_card', 'psr-sheet' not in fn_nc and 'psr-cards' not in fn_nc and 'psr-press' not in fn_nc)
ok('R10_no_metric_stub', '典禮後仍有人提起' not in fn_nc)
ok('R11_no_trophy_icon', 'iconHtml112("🏆")' not in fn_nc)
# psr-fellows63 嗰個 class 係 awards63FellowsHtml 入面出（helper 自己包），唔喺 render fn 字面——
# 渲染結果有嗰個 class 由 logic test b3 驗。
ok('R12_kept_bits', 'awards63FellowsHtml(felCat186)' in fn
   and 'psr-rep62' in fn and 'psr-weak62' in fn and 'psr-comfort147' in fn and '幕前聲望 ' in fn)
ok('R13_metric_second_page', 'metricHead214' in fn and 'np214-headline2' in fn and 'awardWinLine149' in fn)

# ---- (2) ★統一 ----
fel = seg('function awards63FellowsHtml(', 'function awardWinner149(')
fel_nc = strip_comments(fel)
ok('S01_fellows_star_mark', '"★ "' in fel and '★為得主' in fel)
ok('S02_fellows_no_trophy', 'iconHtml112("🏆")' not in fel_nc)
ok('S02b_won_player_row_restored', 'isWon211' in fel_nc and '陳偉翔' in fel_nc
   and 'parts.unshift' in fel_nc and 'repWorkTitle' in fel_nc)  # v20a214 工人 4：v211 C1 還原——won 版同屆提名加玩家一行＋圖例，★統一嗰陣誤刪咗
ok('S03_result_path_no_trophy', 'iconHtml112("🏆")' not in fn_nc)
ok('S04_star_legend_in_render_path', '★為得主' in html and 'np214AwardPhoto214' in html)

# ---- (3) 相片 ----
ok('P01_photo_const', 'const NP214_AWARD_PHOTOS_214' in html
   and 'np214_award_awi' in html and 'np214_award_lok' in html)
ok('P02_photo_paths', 'assets/story/newspaper/photo_awi_ceremony.webp' in html
   and 'assets/story/newspaper/photo_lok_ceremony.webp' in html)
for stem in ('photo_awi_ceremony', 'photo_lok_ceremony'):
    p = os.path.join(ROOT, 'assets', 'story', 'newspaper', stem + '.webp')
    ok('P03_file_exists_' + stem, os.path.exists(p))
    if os.path.exists(p):
        ok('P04_file_small_' + stem, os.path.getsize(p) < 100 * 1024)
        try:
            from PIL import Image
            im = Image.open(p).convert('RGB')
            # WebP 唔保 mode 'L'，驗像素灰階：抽樣最大通道差 <= 2/255
            px = im.resize((52, 64)).getdata()
            worst = max(max(abs(r - g), abs(g - b)) for (r, g, b) in px)
            ok('P05_grayscale_520w_' + stem, im.width == 520 and worst <= 2)
        except Exception as e:
            ok('P05_grayscale_520w_' + stem + ' (PIL unavailable: %s)' % e, False)
ok('P06_news82_merge', 'NP214_AWARD_PHOTOS_214[k]' in html and 'NEWS82_IMGS' in html)
ok('P07_morning_imgkey', html.count('imgKey: imgKey214') == 2)
ok('P08_award_enqueue_photo', 'np214AwardPhoto214(pack, opts)' in seg('function enqueueNewspaperFromAward(', 'function newspaperStoryLists()'))
ok('P09_enqueue_stores_imgkey', 'imgKey: String(raw.imgKey' in html)

# ---- (4) 術語掃蕩 ----
exact = seg('const TEXTFIX55_EXACT = {', 'const TEXTFIX55_SKIP_KEYS = {')
# RW-7：NP214 6 條已刪——舊 key（碟市／臨記席）唔再喺 EXACT 段；新字串喺 stub／VENUE99／AWARDS188 直出（見 T03–T06）。
ok('T01_np214_deleted', '碟市' not in exact and '臨記席' not in exact)
# v20a243 RW-6：TEXTFIX55_GIG_SUB 已刪（舊通告庫專用；新庫無夜半靈異職銜，0 命中）。
# 「夜半靈異主題曲主唱」唔可以出現喺 index.html 任何位置。
ok('T02_gigsub_deleted_v243', 'const TEXTFIX55_GIG_SUB' not in html and '夜半靈異主題曲主唱' not in html)
venue = seg('const VENUE99_INVITE_DEK = {', 'const VENUE99_NEWS_LINE')
venue += seg('const VENUE99_NEWS_LINE = {', 'const venue99ApplyOverlay')
ok('T03_venue99_clean', '誰上台領獎' in venue and '陳偉翔的名字出現在典禮側記上' in venue  # v526 E4：press dek 改通用寫法，唔寫「第一次」
   and '掌聲未完' in venue and '碟市' not in strip_comments(venue) and '臨記席' not in strip_comments(venue))
awd188 = strip_comments(seg('const AWARDS188_CATEGORIES = {', 'function awards188ApplyNpOverlay('))
ok('T04_awards188_clean', '樂壇怎樣叫人的名字' in awd188 and '錄音室還有下一更' in awd188
   and '碟市' not in awd188 and '臨記席' not in awd188)
pick = strip_comments(seg('function awardsPickPressNews(', 'function awardsMetricEchoLabel('))
ok('T05_pick_clean', '觀禮席都有鏡頭掃過' in pick and '臨記席' not in pick)
metric = strip_comments(seg('function awardsMetricEchoLabel(', 'function awards63InviteBitHtml('))
ok('T06_metric_clean', '銷量榜' in metric and '碟市' not in metric)
# 全檔掃蕩：TEXTFIX55_EXACT 塊＋全部 /* */ 註解攞走之後，唔可以再有碟市／臨記席
rest = remove_const('TEXTFIX55_EXACT')
rest = strip_comments(rest)
ok('T07_global_no_disc_market', '碟市' not in rest)
ok('T08_global_no_extra_seat', '臨記席' not in rest)
# 「夜半靈異主題曲主唱」v20a243 已隨 TEXTFIX55_GIG_SUB 一併刪除，唔可以出現喺 index.html 任何位置
render_paths = fn + fel + pick + metric + seg('function enqueueNewspaperFromAward(', 'function newspaperStoryLists()')
ok('T09_no_bad_worktitle_in_render', '夜半靈異主題曲主唱' not in render_paths)
ok('T10_no_bad_worktitle_in_awards188', '夜半靈異主題曲主唱' not in awd188)

# ---- (5) presentAwardResult：唔再 toast ----
pres = seg('function presentAwardResult(', 'function presentAwardInvite(')
ok('A01_no_toast', 'toast(' not in strip_comments(pres))
ok('A02_keep_button', '收起報紙' in pres and 'awardSheet:true' in pres and '翌日早上' in pres)  # v525 A3：掣改「收起報紙」，加翌日早上過場

# ---- (6) 紅線 ----
ok('X01_save_key', html.count('starVolunteer_map_v19w') == 10)
ok('X02_version', html.count('"v20a10"') == 7)
ok('X03_softrev', 's107' in html)
ok('X04_wrap_untouched_fn', 'function enqueueNewspaperFromWrap(' in html and 'function press94FillLines(' not in html)
try:
    st = subprocess.run(['git', '-C', ROOT, 'status', '--porcelain'], capture_output=True, text=True, timeout=30).stdout
    touched = [l for l in st.splitlines() if l[3:].startswith('content/')]
    # v217 豁免（語言審核，已拍板）：以下 15 個 content JSON 係 v217 語言審核改動；其餘一律唔准郁。
    # v218 豁免（已拍板修復票）：B3 標題甩字＋A5 教學 locale 兩檔。
    _v217_allowed = {'content/SANDBOX_BEHAVIOR_GATE_N1_N5_SOFT_STUB_v1.json',
        'content/SOFT_RUMOR_BEHAVIOR_GATE_PLAYTEST_FIX_v1.json',
        'content/STUB_RUMOR_FRAGMENTS_v1.json',
        'content/STUB_STORY_BEATS_FREEPLAY_SLOTS_v1.json',
        'content/STUB_NEWSPAPER_MORNING_SOFT_v1.json',
        'content/tutorial_zh_HK.json',
        'content/events_zh_HK.json', 'content/gift_react_copy.json',
        'content/gigs_1988.json', 'content/gigs_1989.json',
        'content/gigs_1990.json', 'content/gigs_1991.json',
        'content/npc_lines_core.json', 'content/story_beats_phase1.json',
        'content/story_detail_c1_to_c17.json',
        'content/story_detail_rival_mentor.json',
        'content/story_detail_romance_vera_hiu_choi.json'}
    # v210 豁免（編號統一 C→N，已拍板）：以下 18 個 content JSON 係 v210 有意改動——
    # 15 檔內容 C→N 置換（含 3 檔改名，舊名＋新名一併列出，git status 會見到 D 舊名＋?? 新名）。
    _v210_allowed = {'content/MOCK_STORY_DENG_LINE_MEET_SOFT_v1.1.json',
        'content/MOCK_STORY_DENG_LINE_MEET_SOFT_v1.json',
        'content/MOCK_STORY_DENG_LINE_PUSH_SOFT_v1.json',
        'content/MOCK_STORY_DUAL_MEET_THICKEN_SOFT_v1.json',
        'content/SANDBOX_BEHAVIOR_GATE_C1_C5_SOFT_STUB_v1.json',
        'content/SANDBOX_BEHAVIOR_GATE_N1_N5_SOFT_STUB_v1.json',
        'content/SOFT_PROGRESS_SEED_C3_C5_DENG_v1.json',
        'content/SOFT_PROGRESS_SEED_DUAL_MEET_THICKEN_v1.json',
        'content/SOFT_PROGRESS_SEED_N3_N5_DENG_v1.json',
        'content/STUB_NEWSPAPER_STORY_SOFT_v1.json',
        'content/STUB_STORY_BEATS_FREEPLAY_SLOTS_v1.json',
        'content/gift_prefs.json', 'content/gift_react_copy.json',
        'content/story_detail_c1_to_c17.json',
        'content/story_detail_n1_to_n17.json',
        'content/story_detail_rival_mentor.json',
        'content/story_detail_romance_lan_xu.json',
        'content/story_detail_romance_vera_hiu_choi.json'}
    # v229 豁免（新通告庫 B1，已拍板）：新增 content/gigs_new.json 一檔（240 張新庫，顯示年直寫；舊 pack 唔郁）。
    _v229_allowed = {'content/gigs_new.json'}
    # v229 B3 豁免（換庫：刪舊庫＋新庫做唯一來源，已拍板）：以下 15 個舊通告庫 JSON 係 B3 有意刪除
    # （5 個舊 pack＋6 個舊版檔＋4 個 PATCH 檔；新庫 gigs_new.json 係唯一來源）。
    _v229_b3_allowed = {'content/gigs_1988.json', 'content/gigs_1989.json',
        'content/gigs_1990.json', 'content/gigs_1991.json', 'content/gigs_1992.json',
        'content/gigs_1988_3.2.5-soft.json', 'content/gigs_1988_3.2.7-soft.json',
        'content/gigs_1988_3.2.8-soft.json', 'content/gigs_1988_3.2.9-soft.json',
        'content/gigs_1988_3.2.10-soft.json',
        'content/gigs_1988_v3.2.9_soft_pre_phase_d_vocal_backup.json',
        'content/PATCH_GIGS_1988_3_2_6_SOFT.json',
        'content/PATCH_GIGS_1988_3_2_8_SOFT.json',
        'content/PATCH_GIGS_1988_3_2_9_SOFT.json',
        'content/PATCH_GIGS_1988_FAVOR_RUMOR_REMAIN21_v1.json'}
    # v229 B7 豁免（Q11 刪 stub 債，已拍板）：content/STUB_FAVOR_DEBT_SEASON_v1.json 刪 debt_slot_ngai_01 一筆。
    _v229_b7_allowed = {'content/STUB_FAVOR_DEBT_SEASON_v1.json'}
    # v239 豁免（語言重寫 RW-4，已拍板）：頒獎＋殺青兩檔逐句重寫（晨報／故事報紙兩檔已喺 v217／v210 豁免入面）。
    _v239_allowed = {'content/STUB_AWARDS_CEREMONY_v1.json', 'content/STUB_POST_SHOOT_REWARDS_v1.json'}
    # v241 豁免（語言重寫 RW-5A，已拍板）：以下 14 個 content JSON 係 RW-5A 語言重寫改動
    # （JSON 包組逐句重寫：events／npc／tutorial／beats／gift_react／gift_prefs／items／
    #  freeplay／favor／casting／era／dualMock／dualSeed／sandbox）；其餘一律唔准郁。
    _v241_allowed = {'content/MOCK_STORY_DUAL_MEET_THICKEN_SOFT_v1.json',
        'content/SANDBOX_BEHAVIOR_GATE_N1_N5_SOFT_STUB_v1.json',
        'content/SOFT_PROGRESS_SEED_DUAL_MEET_THICKEN_v1.json',
        'content/STUB_CASTING_TAGS_v1.json', 'content/STUB_ERA_STARS_MVP_v1.json',
        'content/STUB_FAVOR_DEBT_SEASON_v1.json', 'content/STUB_STORY_BEATS_FREEPLAY_SLOTS_v1.json',
        'content/events_zh_HK.json', 'content/gift_prefs.json', 'content/gift_react_copy.json',
        'content/items_gifts.json', 'content/npc_lines_core.json', 'content/story_beats_phase1.json',
        'content/tutorial_zh_HK.json'}
    # v243 豁免（語言重寫 RW-6，已拍板）：content/gigs_new.json 逐句重寫（241 張新庫覆核）。
    _v243_allowed = {'content/gigs_new.json'}
    # v244 豁免（語言重寫 RW-7 工人 B，已拍板）：content/cast_main.json 2 處簡體「周刊」→「週刊」。
    _v244_allowed = {'content/cast_main.json'}
    # RW-8 豁免（語言重寫 RW-8 工人 D，已拍板）：content/MOCK_UI_PHASE3_STAR_CASTING_v1.json 描述類轉書面語
    # （soft-path mock 同步 live STAR_SIGHTINGS 改動：4 星 × silhouetteDesc／distanceLine／rumorTeaser＋hooks 重複行）。
    _rw8_allowed = {'content/MOCK_UI_PHASE3_STAR_CASTING_v1.json'}
    # v268 豁免（角色刪除，已拍板）：content/story_detail_romance_tang.json 成檔刪除；vera_hiu_choi.json 已改（v217／v210 豁免集已有佢）。
    _v268_allowed = {'content/story_detail_romance_tang.json'}
    # v327 豁免（死鎖刪除，已拍板）：content/SCHEMA_FREEPLAY_FRAMEWORK_v1.json 刪 overdueSoftLock 一行
    # （死鎖成把刪走，schema 唔留死引用）。
    _v327_allowed = {'content/SCHEMA_FREEPLAY_FRAMEWORK_v1.json'}
    # v297 豁免（Vera＋關海媚成個移除，已拍板）：以下 6 個 content 檔係 v297 有意改動——
    # gift_prefs／gift_react_copy／cast_main／npc_lines_core 刪 vera／mei 相關行；lan_xu 刪 vera 參照；
    # PLAN_STORY_UI_BEAT_SCHEMA_v1.md 同步更新（其餘 5 檔已有舊豁免集覆蓋，呢度一併列明 v297 批次）。
    _v297_allowed = {'content/gift_prefs.json', 'content/gift_react_copy.json',
        'content/cast_main.json', 'content/npc_lines_core.json',
        'content/story_detail_romance_lan_xu.json', 'content/PLAN_STORY_UI_BEAT_SCHEMA_v1.md'}
    # v342 豁免（R_ 節點 locId 修復，已拍板）：三個 romance pack 刪 playerOffer:false＋crisis when 1991→1990。
    _v342_allowed = {'content/story_detail_romance_lan_xu.json',
        'content/story_detail_romance_vera_hiu_choi.json',
        'content/story_detail_romance_yip_so.json'}
    # v358 豁免（支線複檢 (b) 潤飾＋soft 層鄧麗萍清理，已拍板）：三個 story pack 逐句潤飾
    # （rival_mentor／lan_xu／vera_hiu_choi）；三個 DengLine mock JSON 連同名 .md 成檔刪除
    # （soft 層底稿，live 路徑零讀者，詳見 NOTES_V20A358）。
    _v358_allowed = {'content/story_detail_rival_mentor.json',
        'content/story_detail_romance_lan_xu.json',
        'content/story_detail_romance_vera_hiu_choi.json',
        'content/MOCK_STORY_DENG_LINE_MEET_SOFT_v1.json',
        'content/MOCK_STORY_DENG_LINE_MEET_SOFT_v1.1.json',
        'content/MOCK_STORY_DENG_LINE_PUSH_SOFT_v1.json',
        'content/MOCK_STORY_DENG_LINE_MEET_SOFT_v1.1.md',
        'content/MOCK_STORY_DENG_LINE_PUSH_SOFT_v1.md'}

    # v468 豁免（UI67 文案連貫）：tutorial 教學文案＋頒獎請柬資格用語（入圍／提名→入圍）。
    _v468_allowed = {'content/tutorial_zh_HK.json', 'content/SCHEMA_AWARDS_CEREMONY_v1.json', 'content/STUB_AWARDS_CEREMONY_v1.json'}
    # v505 豁免（UI103 剪報修復，已拍板）：E6 舞獅相片頂部白色空招牌改以樓宇外牆延續（相片像素問題，非 DOM 遮罩）；其餘 key byte-identical。
    _v505_allowed = {'content/news_images_v82.json'}
    ok('X05_content_json_untouched', all(l[3:] in _v217_allowed | _v210_allowed | _v229_allowed | _v229_b3_allowed | _v229_b7_allowed | _v239_allowed | _v241_allowed | _v243_allowed | _v244_allowed | _rw8_allowed | _v268_allowed | _v327_allowed | _v297_allowed | _v342_allowed | _v358_allowed | _v468_allowed | _v505_allowed for l in touched))
except Exception as e:
    ok('X05_content_json_untouched (git unavailable: %s)' % e, False)

print('RESULT ' + ('FAIL ' + str(len(fails)) if fails else 'PASS'))
sys.exit(1 if fails else 0)
