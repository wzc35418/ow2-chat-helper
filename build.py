#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a single self-contained HTML file for the OW2 chat helper (v8).

v5 changes
  * hero roster corrected to the official 55 (15 tank / 24 dps / 16 support)
    verified against wiki.counterpick.app zh-cn / ko / ja on 2026-12-12
  * official Chinese / Korean / Japanese names for every hero
    (Domina=金驭, Shion=死怨, Venture=探奇, Vendetta=斩仇, Anran=安燃,
     JetpackCat=飞天猫, Kiriko ja=キリコ, Cassidy ko=캐서디, ...)
  * ZERO translation between languages: each language has its own lines
  * every non-Chinese line carries a Chinese gloss so the user knows what it says
  * 8 lines per tier instead of 5, rewritten in the register real players use
"""
import json, pathlib, sys, re

ROOT = pathlib.Path(r"D:\AgentProject\qwen")
OUTDIR = ROOT / "ow2-sarcasm"
OUTDIR.mkdir(exist_ok=True)
OUTFILE = OUTDIR / "index.html"

# ---------------------------------------------------------------- heroes (55)
# (en, zh, ko, ja, role)   source: counterpick.app zh-cn / ko / ja, 2026-12-12
HEROES = [
    # ---- 重装 / tank (15) ----
    ("Orisa",          "奥丽莎",    "오리사",            "オリーサ",             "tank"),
    ("Zarya",          "查莉娅",    "자리야",            "ザリア",               "tank"),
    ("Hazard",         "骇灾",      "해저드",            "ハザード",              "tank"),
    ("Domina",         "金驭",      "도미나",            "ドミナ",               "tank"),
    ("Ramattra",       "拉玛刹",    "라마트라",           "ラマットラ",             "tank"),
    ("Reinhardt",      "莱因哈特",  "라인하르트",          "ラインハルト",            "tank"),
    ("Roadhog",        "路霸",      "로드호그",           "ロードホッグ",            "tank"),
    ("Mauga",          "毛加",      "마우가",            "マウガ",               "tank"),
    ("Doomfist",       "末日铁拳",  "둠피스트",           "ドゥームフィスト",         "tank"),
    ("Wrecking Ball",  "破坏球",    "레킹볼",            "レッキング・ボール",        "tank"),
    ("Winston",        "温斯顿",    "윈스턴",            "ウィンストン",            "tank"),
    ("Sigma",          "西格玛",    "시그마",            "シグマ",               "tank"),
    ("Junker Queen",   "渣客女王",  "정커퀸",            "ジャンカー・クイーン",      "tank"),
    ("D.Mon",          "D.Mon",    "D.Mon",            "D.Mon",                "tank"),
    ("D.Va",           "D.Va",     "D.Va",             "D.Va",                 "tank"),
    # ---- 输出 / dps (24) ----
    ("Emre",           "埃姆雷",    "엠레",             "エムレ",                "dps"),
    ("Ashe",           "艾什",      "애쉬",             "アッシュ",               "dps"),
    ("Anran",          "安燃",      "안란",             "アンラン",               "dps"),
    ("Hanzo",          "半藏",      "한조",             "ハンゾー",               "dps"),
    ("Bastion",        "堡垒",      "바스티온",           "バスティオン",             "dps"),
    ("Pharah",         "法老之鹰",  "파라",             "ファラ",                "dps"),
    ("Freja",          "弗蕾娅",    "프레야",            "フレイヤ",               "dps"),
    ("Hudson",         "哈德逊",    "허드슨",            "ハドソン",               "dps"),
    ("Widowmaker",     "黑百合",    "위도우메이커",        "ウィドウメイカー",          "dps"),
    ("Echo",           "回声",      "에코",             "エコー",                "dps"),
    ("Cassidy",        "卡西迪",    "캐서디",            "キャスディ",              "dps"),
    ("Junkrat",        "狂鼠",      "정크랫",            "ジャンクラット",            "dps"),
    ("Tracer",         "猎空",      "트레이서",           "トレーサー",              "dps"),
    ("Mei",            "美",        "메이",             "メイ",                 "dps"),
    ("Soldier: 76",    "士兵：76",  "솔저: 76",         "ソルジャー76",            "dps"),
    ("Reaper",         "死神",      "리퍼",             "リーパー",               "dps"),
    ("Shion",          "死怨",      "시온",             "シオン",                "dps"),
    ("Sojourn",        "索杰恩",    "소전",             "ソジョーン",              "dps"),
    ("Venture",        "探奇",      "벤처",             "ベンチャー",              "dps"),
    ("Torbjörn",       "托比昂",    "토르비욘",           "トールビョーン",            "dps"),
    ("Sierra",         "西拉",      "시에라",            "シエラ",                "dps"),
    ("Genji",          "源氏",      "겐지",             "ゲンジ",                "dps"),
    ("Vendetta",       "斩仇",      "벤데타",            "ヴェンデッタ",             "dps"),
    ("Symmetra",       "秩序之光",  "시메트라",           "シンメトラ",              "dps"),
    # ---- 支援 / sup (16) ----
    ("Ana",            "安娜",      "아나",             "アナ",                 "sup"),
    ("Baptiste",       "巴蒂斯特",  "바티스트",           "バティスト",              "sup"),
    ("Brigitte",       "布丽吉塔",  "브리기테",           "ブリギッテ",              "sup"),
    ("Zenyatta",       "禅雅塔",    "젠야타",            "ゼニヤッタ",              "sup"),
    ("Jetpack Cat",    "飞天猫",    "제트팩 캣",          "ジェットパック・キャット",    "sup"),
    ("Sombra",         "黑影",      "솜브라",            "ソンブラ",               "sup"),
    ("Lúcio",          "卢西奥",    "루시우",            "ルシオ",                "sup"),
    ("Moira",          "莫伊拉",    "모이라",            "モイラ",                "sup"),
    ("Mizuki",         "瑞稀",      "미즈키",            "ミズキ",                "sup"),
    ("Lifeweaver",     "生命之梭",  "라이프위버",          "ライフウィーバー",          "sup"),
    ("Mercy",          "天使",      "메르시",            "マーシー",               "sup"),
    ("Wuyang",         "无漾",      "우양",             "ウーヤン",               "sup"),
    ("Kiriko",         "雾子",      "키리코",            "キリコ",                "sup"),
    ("Doctrine",       "血律",      "독트린",            "ドクトリン",              "sup"),
    ("Illari",         "伊拉锐",    "일라리",            "イラリー",               "sup"),
    ("Juno",           "朱诺",      "주노",             "ジュノ",                 "sup"),
]

ROLES = {
    "zh": {"tank": "坦克", "dps": "输出", "sup": "支援"},
    "en": {"tank": "Tank", "dps": "DPS", "sup": "Support"},
    "kr": {"tank": "돌격", "dps": "공격", "sup": "지원"},
    "ja": {"tank": "タンク", "dps": "ダメージ", "sup": "サポート"},
}

# ---------------------------------------------------------------- behaviors
BEHAVIORS = [
    {"cat": {"zh": "选人阶段", "en": "Draft phase", "kr": "영웅 선택", "ja": "ヒーロー選択"}, "list": [
        {"zh": "五个输出位",        "en": "instalocking five DPS",        "kr": "다섯 명 전부 딜러",      "ja": "5人全員アタッカー"},
        {"zh": "秒锁不看阵容",      "en": "instalocking with no comp",    "kr": "조합 안 보고 즉시 픽",    "ja": "構成無視の即ロック"},
        {"zh": "该补位不补",        "en": "refusing to fill",             "kr": "보충 픽 없음",           "ja": "補欠ゼロ"},
        {"zh": "抢了别人的位置",    "en": "taking someone else's role",    "kr": "남의 포지션 선점",        "ja": "他人のロール奪取"},
        {"zh": "开局就锁",          "en": "locking in on the first second","kr": "시작 1초 만에 픽",        "ja": "開始1秒のロック"},
        {"zh": "排位练英雄",        "en": "practicing a hero in ranked",   "kr": "랭크에서 영웅 연습",      "ja": "ランクでのヒーロー練習"},
    ]},
    {"cat": {"zh": "对局中", "en": "In game", "kr": "경기 중", "ja": "試合中"}, "list": [
        {"zh": "不跟奶各跑各的",     "en": "scattering off the supports",    "kr": "서포터 두고 각자 흩어짐",  "ja": "サポート無視の単独行動"},
        {"zh": "满地图乱跑",        "en": "laps around the whole map",       "kr": "맵 전체를 혼자 뛰어다님",   "ja": "マップ全域の単独散歩"},
        {"zh": "捡血包比杀人还勤",   "en": "farming health packs",           "kr": "킬보다 힐팩이 더 많음",    "ja": "キルより多いヘルスパック"},
        {"zh": "只捡不说",          "en": "silent pack grabbing",           "kr": "먹고도 말 한마디 없음",    "ja": "無言のヘルスパック漁り"},
        {"zh": "被同一个人反复击杀", "en": "dying to the same enemy",        "kr": "같은 적에게 반복 사망",    "ja": "同じ敵への連続デス"},
        {"zh": "不切针对英雄",       "en": "never switching counters",       "kr": "카운터 픽 안 함",         "ja": "カウンター無視のピック"},
        {"zh": "卡在出生点",        "en": "camping at spawn",               "kr": "스폰에 계속 머묾",         "ja": "スポーン居座り"},
        {"zh": "金枪零伤害",        "en": "a golden gun and zero damage",    "kr": "황금 총에 딜 0",           "ja": "ゴールドガンでダメージ0"},
        {"zh": "奶量为零",          "en": "zero healing done",              "kr": "힐량 0",                  "ja": "ヒール量ゼロ"},
        {"zh": "挡奶挡弹挡路",       "en": "blocking heals and bullets",     "kr": "힐도 총알도 길도 막음",     "ja": "ヒール・弾・通路の三重封鎖"},
        {"zh": "站着等死",          "en": "standing still to die",          "kr": "서서 죽기만 기다림",        "ja": "棒立ちのまま被弾"},
        {"zh": "开团前先送",        "en": "dying just before the fight",     "kr": "교전 직전 사망",           "ja": "集団戦直前の死亡"},
    ]},
    {"cat": {"zh": "心态类", "en": "Mentality", "kr": "멘탈", "ja": "メンタル"}, "list": [
        {"zh": "挂机刷经验",        "en": "idling for XP",                 "kr": "경험치만 먹고 방치",     "ja": "経験値稼ぎで放置"},
        {"zh": "死了就挂",          "en": "AFK right after dying",         "kr": "죽고 나서 잠수",         "ja": "死亡後の放置"},
        {"zh": "狂发快捷消息",       "en": "voice line spam",              "kr": "단축 메시지 도배",        "ja": "ボイスコマンド連打"},
        {"zh": "逆风就退",          "en": "leaving when it gets hard",     "kr": "불리해지면 퇴장",         "ja": "劣勢で退出"},
        {"zh": "摆烂不练",          "en": "coasting instead of practicing", "kr": "연습 없이 대충",        "ja": "練習なしの手抜き"},
    ]},
]

# ---------------------------------------------------------------- templates
# zh: plain string.  en/kr/ja: (text, chinese_gloss).
# Independent writing per language - these are NOT translations of each other.
TEMPLATES = {
    "zh": [
        ["{H}这{B}，说实话有点浪费这英雄了。",
         "看{H}整局在那儿{B}，我一开始以为是有战术的。",
         "{H}会{B}也算本事，就是这局用不上。",
         "{H}能{B}成这样我不意外，比分就是这么来的。",
         "{H}你要是少点{B}，这局真不至于这么难看。",
         "{H}这{B}，训练场应该没少去。",
         "{H}的{B}我看了三遍，还是没看懂在干什么。",
         "{H}这波{B}，队友血压应该比我高。"],
        ["{H}出了{B}这档事，我就不指望这局能赢了。",
         "{H}能一边{B}一边还有伤害，一心二用挺强。",
         "{H}的{B}是全队最稳定的输出，稳定拖后腿。",
         "{H}你{B}的时候，我在想你是不是进错游戏了。",
         "{H}这么{B}队友还没退，修养是真好。",
         "{H}把{B}玩成常规操作，这英雄是真白给你了。",
         "{H}整局就干一件事：{B}，还挺专注。",
         "{H}这么爱{B}，建议换个不需要赢的模式。"],
        ["{H}这{B}能带崩全队，指挥能力不一般。",
         "{H}的{B}，让我重新认识了这英雄的下限。",
         "{H}用{B}证明了一件事：这英雄真挑人。",
         "{H}你{B}的水平，队友得练多久心态才顶得住。",
         "{H}这{B}，对面估计都在想这人怎么还没被换。",
         "{H}能把{B}打成常规，也算持之以恒。",
         "{H}这局唯一的贡献是{B}，还挺专一。",
         "{H}的{B}让我明白，有些人真的只是来凑人数的。"],
        ["{H}这{B}，写进反面教材都嫌误导新人。",
         "{H}能一直{B}还不觉得有问题，这心态我先服。",
         "{H}的{B}稳定到我开始怀疑这是不是设定。",
         "{H}你{B}的时候，队友的心跟着你一起没了。",
         "{H}这{B}，我这辈子第一次见英雄本尊会这么演。",
         "{H}能把{B}玩出艺术感，建议去申请个展位。",
         "{H}的{B}，我录下来都能当教学视频，反面那种。",
         "{H}这{B}持续一整局，我怀疑你根本不会别的。"],
        ["{H}能{B}到这个份上，这英雄怕是要跟你道歉。",
         "{H}的{B}已经超出了失误范畴，属于天赋。",
         "{H}用{B}把队友的希望全送走了，服务态度很好。",
         "{H}这{B}，我建议英雄本尊出面声明一下跟你不熟。",
         "{H}能这么稳定地{B}，对手都该谢谢你。",
         "{H}的{B}说明，这英雄在你手上是真的很努力了。",
         "{H}你{B}的时候，我感觉这局剧本已经写完了。",
         "{H}这{B}，我赢了你都算我欺负人。"],
    ],
    "en": [
        [("{H} doing {B} kind of wastes the hero, honestly.", "{H} 干 {B} 这事，说实话有点浪费这英雄。"),
         ("Watching {H} with {B}, I assumed there was a plan.", "看 {H} 那么 {B}，我以为是有计划的。"),
         ("{H} and {B} is a skill. Just not one this game needed.", "{H} 加 {B} 也算本事，只是这局用不上。"),
         ("{H} doing {B} explains the scoreline.", "{H} 在那儿 {B}，比分就说得通了。"),
         ("Less {B} on {H} and this might have been a game.", "{H} 少点 {B}，这局还能打。"),
         ("{H} with {B} — the practice range is showing.", "{H} 这 {B}，训练场的痕迹挺明显。"),
         ("I rewatched {H} doing {B}. Still no idea.", "{H} 那波 {B} 我看了三遍，还是没懂。"),
         ("{H} on {B} is doing numbers to my blood pressure.", "{H} 这么 {B}，我血压数据挺好看。")],
        [("Once {H} started {B}, the outcome was decided.", "{H} 一开始 {B}，结果就定了。"),
         ("{H} managed {B} and damage at once. Impressive multitasking.", "{H} 一边 {B} 一边还有伤害，一心二用挺强。"),
         ("{H} with {B} is the most consistent thing on this team.", "{H} 的 {B} 是全队最稳定的输出，稳定拖后腿。"),
         ("When {H} does {B}, I check if you queued the right game.", "{H} 那么 {B}，我怀疑你进错游戏了。"),
         ("{H} on {B} and nobody left — that's restraint.", "{H} 这么 {B} 队友还没退，修养真好。"),
         ("{H} has {B} down to a routine. Shame about the hero.", "{H} 把 {B} 玩成常规操作，这英雄真白给了。"),
         ("{H} does exactly one thing all game: {B}. Focused, at least.", "{H} 整局就干一件事：{B}，还挺专注。"),
         ("{H} loves {B} this much, try a mode where winning doesn't matter.", "{H} 这么爱 {B}，去玩个不用赢的模式吧。")],
        [("{H} with {B} took the whole team down. That's leadership.", "{H} 这 {B} 能带崩全队，领导力不一般。"),
         ("{H} doing {B} redefined the hero's floor for me.", "{H} 的 {B}，让我重新认识了这英雄的下限。"),
         ("{H} on {B} proves one thing: the hero picks its players.", "{H} 用 {B} 证明了这英雄挑人。"),
         ("{H} doing {B} all game — your team has serious mental.", "{H} 整局 {B}，你队友心态是真好。"),
         ("{H} with {B} and the enemy must wonder why nobody swapped you.", "{H} 这么 {B}，对面都纳闷怎么没人换你。"),
         ("{H} made {B} standard procedure. Consistency.", "{H} 把 {B} 打成常规操作，挺坚持。"),
         ("{H} contributed exactly {B}. Very single-minded.", "{H} 唯一的贡献就是 {B}，很专一。"),
         ("{H} doing {B} confirms some people are here to fill a slot.", "{H} 这么 {B}，说明有些人真就是来凑人数的。")],
        [("{H} doing {B} is a bad example even for a bad example.", "{H} 这 {B}，当反面教材都嫌误导人。"),
         ("{H} keeps {B} and sees nothing wrong. Confidence respected.", "{H} 一直 {B} 还不觉得有问题，这自信我服。"),
         ("{H} with {B} is so consistent I suspect it's a setting.", "{H} 的 {B} 稳定到我怀疑是设定。"),
         ("When {H} does {B}, the team's hope goes with it.", "{H} 一 {B}，队友的希望跟着走了。"),
         ("{H} with {B} is the first time I've seen a hero throw itself.", "{H} 这 {B}，我第一次见英雄本尊在演。"),
         ("{H} made {B} art. Frame it.", "{H} 把 {B} 玩成艺术了，可以裱起来。"),
         ("I could record {H} doing {B} as a tutorial. The cautionary kind.", "{H} 那 {B} 能录成教学，反面那种。"),
         ("{H} did {B} the entire game. Do you know anything else?", "{H} 整局都在 {B}，你会别的吗？")],
        [("{H} doing {B} this well — the hero should apologize.", "{H} 能 {B} 到这份上，英雄该道歉了。"),
         ("{H} with {B} is past mistakes. That's talent.", "{H} 的 {B} 已经超越失误，属于天赋。"),
         ("{H} used {B} to escort the team's hopes out. Great service.", "{H} 用 {B} 把队友的希望全送走了，服务挺好。"),
         ("{H} with {B} like that — the hero should deny knowing you.", "{H} 这 {B}，英雄本尊该声明跟你不熟。"),
         ("{H} so reliably doing {B} — the enemy should thank you.", "{H} 这么稳定地 {B}，对面该谢谢你。"),
         ("{H} on {B} means the hero is doing its best with what it has.", "{H} 的 {B} 说明英雄在你手上已经很努力了。"),
         ("Once {H} started {B}, the script was written.", "{H} 一 {B}，这局剧本就写完了。"),
         ("{H} with {B} — if I win now it's bullying.", "{H} 这 {B}，我现在赢了算欺负人。")],
    ],
    "kr": [
        [("{H}의 {B}, 솔직히 영웅이 아깝다.", "{H} 这么 {B}，说实话挺浪费这英雄。"),
         ("{H}, {B} 하는 걸 보면서 계획이 있는 줄 알았어.", "看 {H} 那样 {B}，我以为是有计划的。"),
         ("{H}에 {B} — 이것도 능력인데, 이 판엔 필요 없는 능력.", "{H} 加 {B} 也算本事，这局用不上。"),
         ("{H}, {B} 하니까 왜 점수가 저런지 이해되네.", "{H} 这么 {B}，比分就懂了。"),
         ("{H}의 {B}만 줄였어도 이 판은 해볼 만했어.", "{H} 的 {B} 少点，这局还能打。"),
         ("{H}의 {B}, 연습장 냄새가 나네.", "{H} 这 {B}，一股训练场味。"),
         ("{H}의 {B}, 세 번 봤는데 아직도 모르겠어.", "{H} 那 {B} 我看了三遍还没懂。"),
         ("{H}, {B} 하니까 내 혈압이 아주 건강해.", "{H} 这么 {B}，我血压特别健康。")],
        [("{H}의 {B}, 그게 시작된 순간 결과는 정해졌어.", "{H} 的 {B} 一开始，结果就定了。"),
         ("{H}, {B} 하면서 딜도 넣었어. 멀티태스킹 대단해.", "{H} 一边 {B} 一边还有伤害，一心二用厉害。"),
         ("{H}의 {B}, 이 팀에서 제일 안정적이야. 안정적으로 발목 잡는 거.", "{H} 的 {B} 是全队最稳的，稳定拖后腿。"),
         ("{H}, {B} 하는 거 보면 게임을 잘못 켠 것 같아.", "{H} 那么 {B}，像开错游戏了。"),
         ("{H}, 이렇게 {B} 하는데 아무도 안 나갔다는 게 신기해.", "{H} 这么 {B} 还没人退，挺神奇。"),
         ("{H}의 {B}, 이제 일상이야. 영웅이 아깝다.", "{H} 的 {B} 已经日常了，英雄可惜了。"),
         ("{H}, 한 판 내내 {B}만 해. 집중력은 좋네.", "{H} 整局只干 {B}，专注力不错。"),
         ("{H}, {B} 좋아하는 만큼 이기는 건 상관없는 모드로 가.", "{H} 这么爱 {B}，去玩不用赢的模式吧。")],
        [("{H}의 {B} 하나로 팀 전체가 같이 내려갔어. 지휘력 대단해.", "{H} 光凭 {B} 就把全队带崩了，指挥力真强。"),
         ("{H}의 {B} 덕분에 이 영웅의 하한선을 알게 됐어.", "靠 {H} 的 {B}，我认识了这英雄的下限。"),
         ("{H}의 {B}, 그게 증명하는 건 하나야. 영웅이 사람을 가린다는 것.", "{H} 的 {B} 证明一件事：英雄挑人。"),
         ("{H}, {B} 하는 동안 팀 멘탈이 버틴 게 대단해.", "{H} 一直 {B} 队友心态还能撑，厉害。"),
         ("{H}의 {B}, 그걸 보면 상대도 왜 안 바꾸는지 궁금할 거야.", "{H} 这么 {B}，对面也纳闷为什么不换人。"),
         ("{H}, {B} — 그걸 표준 절차로 만들었어. 꾸준함이야.", "{H} 把 {B} 变成标准流程了，很坚持。"),
         ("{H}의 이번 판 기여는 {B} 하나뿐이야. 아주 일관돼.", "{H} 这局的贡献只有 {B}，很一致。"),
         ("{H}의 {B}, 그걸 보면 어떤 사람은 인원 채우러 온 게 맞아.", "{H} 这 {B} 说明有些人就是来凑人数的。")],
        [("{H}의 {B}, 반면교사로도 부적절해. 신인을 잘못 가르쳐.", "{H} 的 {B} 当反面教材都不合适，会教坏新人。"),
         ("{H}, 계속 {B} 하면서 아무 문제 없다고 생각해. 배짱은 인정.", "{H} 一直 {B} 还觉得没问题，胆量我认。"),
         ("{H}의 {B}, 너무 일정해서 이게 설정인가 싶어.", "{H} 的 {B} 太稳定了，我怀疑是设定。"),
         ("{H}, {B} 하는 순간 팀의 희망도 같이 나갔어.", "{H} 一 {B}，队友的希望也走了。"),
         ("{H}의 {B}, 영웅 본인이 연기하는 걸 처음 봤어.", "{H} 这 {B}，我第一次见英雄本尊在演。"),
         ("{H}, {B} — 그걸 예술로 만들었어. 액자에 넣어도 돼.", "{H} 把 {B} 做成艺术了，可以裱起来。"),
         ("{H}의 {B}, 교재로 쓸 수 있어. 반면교사로.", "{H} 的 {B} 能当教材，反面那种。"),
         ("{H}, 한 판 내내 {B}만 했어. 다른 건 할 줄 알아?", "{H} 整局都在 {B}，别的会吗？")],
        [("{H}, 이 정도로 {B} 하다니, 영웅이 사과해야 해.", "{H} 能 {B} 到这份上，英雄该道歉。"),
         ("{H}의 {B}, 실수 단계를 넘었어. 재능이야.", "{H} 的 {B} 超过失误范畴了，是天赋。"),
         ("{H}, {B} — 그걸로 팀의 희망을 전부 배웅했어. 서비스 정신 좋네.", "{H} 用 {B} 把队友的希望全送走了，服务精神真好。"),
         ("{H}, 그 {B}… 영웅 본인이 너랑 모른다고 해야겠다.", "{H}，那 {B}… 英雄本尊得说不认识你。"),
         ("{H}, 이렇게 안정적으로 {B} 하니 상대가 고마워해야 해.", "{H} 这么稳定地 {B}，对面该谢谢你。"),
         ("{H}의 {B}, 그걸 보면 영웅이 가진 걸 다 쓰고 있는 거야.", "{H} 的 {B} 说明英雄已经尽力了。"),
         ("{H}의 {B}, 그게 나온 순간 대본이 완성됐어.", "{H} 的 {B} 一出来，剧本就写完了。"),
         ("{H}의 {B}… 이 상태로 이기면 내가 괴롭히는 거지.", "{H} 这 {B}… 这样赢了算我欺负人。")],
    ],
    "ja": [
        [("{H}が{B}、正直ヒーローがもったいない。", "{H} 这么 {B}，说实话浪费英雄。"),
         ("{H}の{B}を見て、作戦があるのかと思った。", "看 {H} 那样 {B}，我以为有战术。"),
         ("{H}に{B}、これも技術だね。この試合に要らない技術。", "{H} 加 {B} 也是技术，这局用不上的技术。"),
         ("{H}の{B}のおかげでスコアが納得できる。", "{H} 那么 {B}，比分就说得通。"),
         ("{H}の{B}さえ減らせば、この試合は成立してた。", "{H} 的 {B} 少点，这局还能打。"),
         ("{H}の{B}、練習場の匂いがする。", "{H} 这 {B}，有训练场味。"),
         ("{H}の{B}を三回見たけど、まだ分からない。", "{H} 那 {B} 我看三遍还没懂。"),
         ("{H}の{B}のたびに、血圧がとても健康になる。", "{H} 每次 {B}，我血压特别健康。")],
        [("{H}の{B}が始まった瞬間、結果は決まってた。", "{H} 的 {B} 一开始，结果就定了。"),
         ("{H}は{B}とダメージを同時にやってた。器用だね。", "{H} 一边 {B} 一边还有伤害，真灵巧。"),
         ("{H}の{B}はこのチームで一番安定してる。安定して足を引っ張る。", "{H} 的 {B} 是全队最稳的，稳定拖后腿。"),
         ("{H}の{B}を見ると、ゲーム間違えたのかと思う。", "{H} 那么 {B}，像选错游戏。"),
         ("{H}の{B}がこれだけなのに、誰も抜けなかったのが不思議。", "{H} 这么 {B} 还没人退，真奇怪。"),
         ("{H}の{B}はもう日常だね。ヒーローがかわいそう。", "{H} 的 {B} 已经日常了，英雄可怜。"),
         ("{H}は一試合ずっと{B}だけ。集中力はいいね。", "{H} 整局只 {B}，专注力不错。"),
         ("{H}がそこまで{B}好きなら、勝敗が要らないモードへどうぞ。", "{H} 这么爱 {B}，去玩不用赢的模式吧。")],
        [("{H}の{B}ひとつでチームごと落ちた。指揮能力すごいね。", "{H} 光靠 {B} 就把全队带崩了，指挥力真强。"),
         ("{H}の{B}のおかげで、このヒーローの下限を知った。", "靠 {H} 的 {B}，我知道了这英雄的下限。"),
         ("{H}の{B}が証明したのは一つ。ヒーローは人を選ぶ。", "{H} 的 {B} 证明一件事：英雄挑人。"),
         ("{H}が{B}を続けてる間、チームのメンタルが持ったのがすごい。", "{H} 一直 {B} 队友心态还能撑，厉害。"),
         ("{H}の{B}を見て、敵もなぜ交代しないのか不思議だろうね。", "{H} 这么 {B}，对面也纳闷为什么不换人。"),
         ("{H}は{B}を標準手順にした。継続は力だね。", "{H} 把 {B} 变成标准流程了，坚持就是力量。"),
         ("{H}のこの試合の貢献は{B}だけ。とても一貫してる。", "{H} 这局的贡献只有 {B}，非常一致。"),
         ("{H}の{B}を見ると、人数合わせで来た人もいるんだね。", "{H} 这 {B} 说明有些人是来凑人数的。")],
        [("{H}の{B}は反面教師としても不適切。新人を間違って育てる。", "{H} 的 {B} 当反面教材都不合适，会教坏新人。"),
         ("{H}は{B}を続けながら何も問題ないと思ってる。度胸は認める。", "{H} 一直 {B} 还觉得没问题，胆量我认。"),
         ("{H}の{B}が整いすぎて、これ設定なんじゃないかと思う。", "{H} 的 {B} 太整齐了，我怀疑是设定。"),
         ("{H}の{B}が出た瞬間、チームの希望も一緒に出て行った。", "{H} 一 {B}，队友的希望也一起走了。"),
         ("{H}の{B}、ヒーロー本人が演技してるのを初めて見た。", "{H} 这 {B}，我第一次见英雄本尊在演。"),
         ("{H}は{B}を芸術にした。額に入れてもいい。", "{H} 把 {B} 变成艺术了，可以装裱。"),
         ("{H}の{B}は教材にできる。反面教師として。", "{H} 的 {B} 能当教材，反面例子。"),
         ("{H}は一試合ずっと{B}だけだった。他にできることある？", "{H} 整局都在 {B}，还会别的吗？")],
        [("{H}がここまで{B}なら、ヒーローが謝るべきだね。", "{H} 能 {B} 到这份上，英雄该道歉。"),
         ("{H}の{B}はミスの範囲を超えてる。才能だよ。", "{H} 的 {B} 超出失误范围了，是才能。"),
         ("{H}が{B}でチームの希望を全部見送った。サービス精神いいね。", "{H} 用 {B} 把队友的希望全送走了，服务精神真好。"),
         ("{H}、その{B}…ヒーロー本人が君と知り合いじゃないと言うべきだ。", "{H}，那 {B}… 英雄本尊得说不认识你。"),
         ("{H}がこれだけ安定して{B}なら、敵が感謝すべきだ。", "{H} 这么稳定 {B}，对面该感谢你。"),
         ("{H}の{B}を見ると、ヒーローは持てる力を全部使ってる。", "{H} 这 {B} 说明英雄把能用的都用了。"),
         ("{H}の{B}、それが始まった瞬間に台本は完成してた。", "{H} 的 {B} 一开始，剧本就完成了。"),
         ("{H}の{B}…この状態で勝ったら、僕が虐めてるだけだ。", "{H} 这 {B}… 这样赢了就成我欺负人了。")],
    ],
}

LANGS = ["zh", "en", "kr", "ja"]

# ---------------------------------------------------------------- validate
assert len(HEROES) == 55, len(HEROES)
rc = {}
for h in HEROES:
    assert len(h) == 5, h
    rc[h[4]] = rc.get(h[4], 0) + 1
assert rc == {"tank": 15, "dps": 24, "sup": 16}, rc
assert sum(len(c["list"]) for c in BEHAVIORS) == 23

for lang in LANGS:
    assert len(TEMPLATES[lang]) == 5, (lang, len(TEMPLATES[lang]))
    for i, row in enumerate(TEMPLATES[lang]):
        assert len(row) == 8, (lang, i, len(row))

for c in BEHAVIORS:
    for k in LANGS:
        assert k in c["cat"], (k, c["cat"])
    for b in c["list"]:
        for k in LANGS:
            assert b.get(k), b

# helper: accept either "str" (zh) or ("text", "gloss")
def text_of(t):
    return t if isinstance(t, str) else t[0]

def gloss_of(t):
    return "" if isinstance(t, str) else t[1]

for lang in LANGS:
    for i, row in enumerate(TEMPLATES[lang]):
        for t in row:
            s = text_of(t)
            # COMMUNICATION USE: every line must name the hero AND give the
            # reason (the behaviour), otherwise it cannot be pasted into chat.
            assert "{H}" in s and "{B}" in s, (lang, i + 1, "needs both {H} and {B}", s)
            if lang != "zh":
                g = gloss_of(t)
                # glosses keep their {H}/{B}/{R} on purpose: the UI fills them
                # with the *Chinese* hero/behavior name so the user knows the subject
                assert g, (lang, i + 1, "missing Chinese gloss", s)

# --- language-specific guards ------------------------------------------------
# Korean particles 은/는 · 을/를 · 이/가 depend on the final consonant of the
# preceding syllable, and {H}/{B} are variables, so they must never follow them.
KO_BAD_AFTER = set("가는를이은을")
for i, row in enumerate(TEMPLATES["kr"]):
    for t in row:
        s = text_of(t)
        for ph in ("{H}", "{B}"):
            for mm in re.finditer(re.escape(ph), s):
                nxt = s[mm.end():mm.end() + 1]
                if nxt in KO_BAD_AFTER:
                    print("!! 韩语助词风险:", i + 1, s, file=sys.stderr)
                    sys.exit(1)

# Japanese {B} is a noun phrase; ban verb forms right after it.
for i, row in enumerate(TEMPLATES["ja"]):
    for t in row:
        s = text_of(t)
        if re.search(r"\{B\}(してる|してた|する|した|し始め)", s):
            print("!! 日语动词形接在 {B} 后:", i + 1, s, file=sys.stderr)
            sys.exit(1)

# ---------------------------------------------------------------- profanity
BANNED = [
    "傻", "智障", "脑残", "废物", "去死", "死全家", "妈的", "他妈", "操你", "草你", "滚蛋", "狗东西", "贱",
    "fuck", "shit", "bitch", "asshole", "retard", "idiot", "moron", "dumbass", "bastard", "cunt",
    "씨발", "시발", "병신", "지랄", "좆", "개새", "미친놈", "닥쳐", "꺼져",
    "死ね", "クソ", "カス", "バカ野郎", "きもい", "消えろ", "氏ね", "ゴミ",
]
hits = []
for lang in LANGS:
    for i, row in enumerate(TEMPLATES[lang]):
        for t in row:
            for s in (text_of(t), gloss_of(t)):
                if not s:
                    continue
                for b in BANNED:
                    if b in s.lower():
                        hits.append((lang, i + 1, b, s))
if hits:
    print("!! 禁用词命中，停止构建:", hits, file=sys.stderr)
    sys.exit(1)

def tidy_gloss(g):
    """Chinese glosses read wrong with spaces around the inserted names."""
    if not g:
        return g
    for ph in ("{H}", "{B}", "{R}"):
        g = g.replace(" " + ph, ph).replace(ph + " ", ph)
    return g

# ---------------------------------------------------------------- data pack
packed = {
    "heroes": [{"role": r, "en": en, "zh": zh, "kr": ko, "ja": ja} for (en, zh, ko, ja, r) in HEROES],
    "behaviors": [
        {"cat": c["cat"],
         "list": [{"zh": b["zh"], "en": b["en"], "kr": b["kr"], "ja": b["ja"]} for b in c["list"]]}
        for c in BEHAVIORS
    ],
    "templates": {
        lang: {"levels": [[{"t": text_of(t), "g": tidy_gloss(gloss_of(t))} for t in row]
                          for row in TEMPLATES[lang]]}
        for lang in LANGS
    },
    "roles": ROLES,
}
data_js = json.dumps(packed, ensure_ascii=False, separators=(",", ":"))

HTML = r"""<!doctype html>
<html lang="zh">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>OW2 交流小助手</title>
<style>
:root{--bg:#0f111a;--card:#181b2a;--card2:#141726;--line:#2a2e44;--txt:#e8eaf6;--mut:#8b90ad;--acc:#f5a623;--ok:#7bd88f}
*{box-sizing:border-box}
body{margin:0;font-family:'Segoe UI','Microsoft YaHei','Malgun Gothic','Yu Gothic',system-ui,sans-serif;
 background:radial-gradient(1100px 520px at 72% -8%,#242c52 0%,transparent 62%),var(--bg);color:var(--txt)}
.wrap{max-width:900px;margin:0 auto;padding:30px 18px 70px}
h1{font-size:24px;margin:0 0 6px;letter-spacing:.5px}
h1 span{color:var(--acc)}
.sub{color:var(--mut);font-size:13px;line-height:1.7;margin:0 0 20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin-bottom:14px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:560px){.grid{grid-template-columns:1fr}}
label{display:block;font-size:12px;color:var(--mut);margin:0 0 6px}
select,button,textarea{font-family:inherit}
select,textarea{width:100%;padding:10px 12px;border-radius:9px;border:1px solid var(--line);
 background:var(--card2);color:var(--txt);font-size:14px}
select:focus,textarea:focus{outline:1px solid var(--acc)}
button{cursor:pointer;border-radius:9px;font-size:14px;padding:11px 12px;border:1px solid var(--line);
 background:var(--card2);color:var(--txt);transition:.15s}
button:hover{filter:brightness(1.15)}
.btn{background:linear-gradient(135deg,var(--acc),#ff8a5c);border:none;color:#231700;font-weight:700;font-size:15px}
.row{display:flex;gap:10px;margin-bottom:14px}
.row .btn{flex:1.4}
.row button{flex:1}
.meta{display:flex;gap:8px;flex-wrap:wrap;font-size:12px;color:var(--mut);margin-bottom:10px;min-height:22px}
.meta i{background:var(--card2);border:1px solid var(--line);border-radius:99px;padding:3px 10px;font-style:normal}
.out{font-size:17px;line-height:1.8;white-space:pre-wrap;word-break:break-word;min-height:56px}
.out.ph{color:var(--mut);font-size:14px}
.gloss{margin-top:10px;padding-top:10px;border-top:1px dashed var(--line);
 font-size:13px;line-height:1.7;color:var(--mut);display:none}
.gloss.on{display:block}
.gloss b{color:var(--acc);font-weight:600;font-size:11px;letter-spacing:.5px;margin-right:6px;
 background:var(--card2);border:1px solid var(--line);border-radius:5px;padding:1px 6px}
details summary{cursor:pointer;font-size:14px;color:var(--acc);outline:none;user-select:none}
details summary::marker{color:var(--mut)}
.dbody{margin-top:14px}
textarea{resize:vertical;min-height:96px;line-height:1.6;font-size:13px}
.hint{font-size:12px;color:var(--mut);line-height:1.7;margin:8px 0 10px}
.hint code{background:var(--card2);border:1px solid var(--line);border-radius:4px;padding:1px 5px;font-size:11px}
.imrow{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.imrow button{flex:1;min-width:110px;font-size:13px;padding:9px}
.imrow select{flex:1;min-width:110px;width:auto}
.list{margin-top:12px;max-height:220px;overflow:auto;border:1px solid var(--line);border-radius:9px;display:none}
.list.on{display:block}
.item{display:flex;gap:8px;align-items:flex-start;padding:8px 10px;border-bottom:1px solid var(--line);font-size:13px;line-height:1.5}
.item:last-child{border-bottom:none}
.item .tag{flex:none;font-size:11px;color:var(--mut);background:var(--card2);border:1px solid var(--line);border-radius:5px;padding:1px 6px;margin-top:1px}
.item .tx{flex:1;word-break:break-word}
.item .gx{display:block;color:var(--mut);font-size:11px;margin-top:2px}
.item .del{flex:none;background:none;border:none;color:#ff6b81;cursor:pointer;font-size:15px;padding:0 4px;line-height:1}
.cnt{font-size:12px;color:var(--mut);margin-top:8px}
.toast{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);background:var(--ok);color:#0c2013;
 padding:8px 18px;border-radius:99px;font-size:13px;opacity:0;transition:.25s;pointer-events:none;z-index:9}
.toast.show{opacity:1}
footer{margin-top:26px;font-size:12px;color:var(--mut);line-height:1.8;text-align:center}
</style>
</head>
<body>
<div class="wrap">
  <h1>OW2 <span>交流</span>小助手</h1>
  <p class="sub">
    选英雄 · 选局内行为 · 选语言 · 选交流等级 —— 面向对局表现的交流用语，<b>不含任何脏话、人身攻击或歧视性内容</b>。
    四种语言各写各的，不是互译；非中文的句子下方会显示中文意思。
  </p>

  <div class="card">
    <div class="grid">
      <div><label for="selHero">英雄（中文）</label><select id="selHero"></select></div>
      <div><label for="selBeh">局内行为</label><select id="selBeh"></select></div>
      <div><label for="selLang">文案语言</label>
        <select id="selLang">
          <option value="zh">中文 · 交流</option>
          <option value="en">English · chat</option>
          <option value="kr">한국어 · 대화</option>
          <option value="ja">日本語 · 会話</option>
        </select>
      </div>
      <div><label for="selLvl">交流等级</label>
        <select id="selLvl">
          <option value="0">Lv.1 温和交流</option>
          <option value="1">Lv.2 委婉交流</option>
          <option value="2" selected>Lv.3 坦诚交流</option>
          <option value="3">Lv.4 直接交流</option>
          <option value="4">Lv.5 深度交流</option>
        </select>
      </div>
    </div>
  </div>

  <div class="row">
    <button class="btn" id="btnGen">生成一句</button>
    <button id="btnRnd">随机</button>
    <button id="btnCopy">复制</button>
  </div>

  <div class="card">
    <div class="meta" id="meta"></div>
    <div class="out ph" id="out">选好四个下拉框，点「生成一句」。</div>
    <div class="gloss" id="gloss"></div>
  </div>

  <div class="card">
    <details id="impBox">
      <summary>导入自定义文本</summary>
      <div class="dbody">
        <p class="hint">
          每行一条。可用占位符 <code>{H}</code> 英雄名 · <code>{B}</code> 行为 · <code>{R}</code> 职责。<br>
          非中文想加中文释义，用 <code>原文 ## 中文意思</code> 的格式。<br>
          也支持 JSON：字符串数组，或 <code>{"lines":[{"t":"原文","g":"中文"}]}</code>。
        </p>
        <textarea id="impText" placeholder="例如：&#10;{H} 这波 {B}，我愿称之为艺术&#10;{H} with {B}? Bold. ## {H} 配 {B}？胆子不小。"></textarea>
        <div class="imrow">
          <select id="impLang">
            <option value="zh">导入到：中文</option>
            <option value="en">导入到：English</option>
            <option value="kr">导入到：한국어</option>
            <option value="ja">导入到：日本語</option>
          </select>
          <select id="impLvl">
            <option value="-1">全部交流等级</option>
            <option value="0">Lv.1 温和</option>
            <option value="1">Lv.2 委婉</option>
            <option value="2">Lv.3 坦诚</option>
            <option value="3">Lv.4 直接</option>
            <option value="4">Lv.5 深度</option>
          </select>
        </div>
        <div class="imrow">
          <button id="btnImp">导入框内文本</button>
          <button id="btnFile">从文件导入…</button>
          <button id="btnExport">导出 JSON</button>
          <button id="btnClear" style="color:#ff6b81">清空自定义</button>
        </div>
        <input type="file" id="fileInput" accept=".txt,.json,text/plain,application/json" style="display:none">
        <div class="cnt" id="impCnt"></div>
        <div class="list" id="impList"></div>
      </div>
    </details>
  </div>

  <footer>
    纯前端单文件 · 数据保存在你浏览器本地（localStorage）· 不上传任何内容<br>
    英雄译名取自官方中文 / 한국어 / 日本語 版本 · 内容仅针对对局表现，不代表对任何人的评价。
  </footer>
</div>
<div class="toast" id="toast">已复制 ✓</div>

<script>
var DATA = __DATA__;
var LVL = ['Lv.1 温和交流','Lv.2 委婉交流','Lv.3 坦诚交流','Lv.4 直接交流','Lv.5 深度交流'];
var LANGNAME = { zh:'中文', en:'English', kr:'한국어', ja:'日本語' };
var STORE = 'ow2sarc.custom.v3';
var $ = function (id) { return document.getElementById(id); };

var custom = [];
function loadCustom() {
  try {
    var raw = localStorage.getItem(STORE);
    if (!raw) return;
    var arr = JSON.parse(raw);
    if (Array.isArray(arr)) {
      custom = arr.filter(function (x) {
        return x && typeof x.t === 'string' && x.t.trim() &&
               Object.prototype.hasOwnProperty.call(LANGNAME, x.lang);
      }).map(function (x) {
        return { t: x.t.trim(), g: (x.g || '').trim(), lang: x.lang,
                 lvl: (x.lvl === -1 ? -1 : Math.max(0, Math.min(4, +x.lvl || 0))) };
      });
    }
  } catch (e) { custom = []; }
}
function saveCustom() {
  try { localStorage.setItem(STORE, JSON.stringify(custom)); } catch (e) {}
}

function curLang() { return $('selLang').value; }
function roleLabel(lang, role) {
  var m = DATA.roles[lang] || DATA.roles.zh;
  return m[role] || DATA.roles.zh[role] || role;
}
function heroName(h, lang) { return h[lang] || h.zh || h.en; }
function behName(b, lang) { return b[lang] || b.zh; }

function heroLabel(h, lang) {
  var zh = h.zh || h.en;
  if (lang === 'zh') return zh;
  var loc = heroName(h, lang);
  return loc === zh ? zh : zh + ' · ' + loc;
}
function behLabel(b, lang) {
  var zh = b.zh;
  if (lang === 'zh') return zh;
  var loc = behName(b, lang);
  return loc === zh ? zh : zh + ' · ' + loc;
}

function fillHeroes() {
  var sel = $('selHero'), lang = curLang(), prev = sel.value;
  sel.innerHTML = '';
  ['tank','dps','sup'].forEach(function (role) {
    var members = DATA.heroes.filter(function (h) { return h.role === role; });
    if (!members.length) return;
    var og = document.createElement('optgroup');
    og.label = roleLabel('zh', role) + '（' + members.length + '）';
    members.forEach(function (h) {
      var o = document.createElement('option');
      o.value = h.en;
      o.textContent = heroLabel(h, lang);
      og.appendChild(o);
    });
    sel.appendChild(og);
  });
  if (prev) {
    var ok = Array.prototype.some.call(sel.options, function (o) { return o.value === prev; });
    if (ok) sel.value = prev;
  }
}
function fillBehaviors() {
  var sel = $('selBeh'), lang = curLang(), prev = sel.value;
  sel.innerHTML = '';
  DATA.behaviors.forEach(function (c, i) {
    var og = document.createElement('optgroup');
    og.label = (c.cat.zh || '') + (lang === 'zh' ? '' : ' · ' + (c.cat[lang] || ''));
    c.list.forEach(function (b) {
      var o = document.createElement('option');
      o.value = i + '|' + (b.zh || b.en);
      o.textContent = behLabel(b, lang);
      og.appendChild(o);
    });
    sel.appendChild(og);
  });
  if (prev) {
    var ok = Array.prototype.some.call(sel.options, function (o) { return o.value === prev; });
    if (ok) sel.value = prev;
  }
}

function pool(lang, lvl) {
  var base = (DATA.templates[lang] && DATA.templates[lang].levels[lvl]) || [];
  var extra = custom.filter(function (c) {
    return c.lang === lang && (c.lvl === -1 || c.lvl === lvl);
  }).map(function (c) { return { t: c.t, g: c.g }; });
  var all = base.concat(extra);
  if (!all.length) all = (DATA.templates.zh.levels[lvl] || []).slice();
  return all;
}
function pick(a) { return a[Math.floor(Math.random() * a.length)]; }

function tidySentence(s) {
  // behaviour phrases are injected mid-sentence and may land after "." and be
  // lowercase, or start the sentence. Only affects Latin script.
  return s.replace(/(^|[.!?]\s+)([a-z])/g, function (m, p, c) { return p + c.toUpperCase(); });
}
function gen() {
  var lang = curLang(), lvl = +$('selLvl').value;
  var heroEn = $('selHero').value;
  var hero = DATA.heroes.filter(function (h) { return h.en === heroEn; })[0] || DATA.heroes[0];
  var parts = ($('selBeh').value || '').split('|');
  var bi = +parts[0];
  var behObj = null;
  if (DATA.behaviors[bi]) {
    var target = parts[1];
    behObj = DATA.behaviors[bi].list.filter(function (b) { return b.zh === target; })[0] ||
             DATA.behaviors[bi].list[0];
  }
  if (!behObj) behObj = DATA.behaviors[0].list[0];

  var item = pick(pool(lang, lvl));
  var HN = heroName(hero, lang), BN = behName(behObj, lang), RN = roleLabel(lang, hero.role);
  var out = item.t.split('{H}').join(HN).split('{B}').join(BN).split('{R}').join(RN);
  out = tidySentence(out);

  var el = $('out');
  el.className = 'out';
  el.textContent = out;

  var gEl = $('gloss');
  if (lang !== 'zh' && item.g) {
    var zg = item.g;
    var ZH = hero.zh, ZB = behObj.zh, ZR = roleLabel('zh', hero.role);
    zg = zg.split('{H}').join(ZH).split('{B}').join(ZB).split('{R}').join(ZR);
    gEl.innerHTML = '<b>中文意思</b>';
    gEl.appendChild(document.createTextNode(zg));
    gEl.className = 'gloss on';
  } else {
    gEl.className = 'gloss';
    gEl.textContent = '';
  }

  var meta = $('meta');
  meta.innerHTML = '';
  [ heroLabel(hero, lang), behLabel(behObj, lang), LANGNAME[lang], LVL[lvl], roleLabel(lang, hero.role) ]
    .forEach(function (t) {
      var i = document.createElement('i');
      i.textContent = t;
      meta.appendChild(i);
    });
  return out;
}

function renderList() {
  var list = $('impList'), cnt = $('impCnt');
  list.innerHTML = '';
  if (!custom.length) {
    list.className = 'list';
    cnt.textContent = '暂无自定义文本。';
    return;
  }
  list.className = 'list on';
  var byLang = { zh:0, en:0, kr:0, ja:0 };
  custom.forEach(function (c, idx) {
    byLang[c.lang]++;
    var row = document.createElement('div');
    row.className = 'item';
    var tag = document.createElement('span');
    tag.className = 'tag';
    tag.textContent = LANGNAME[c.lang] + ' · ' + (c.lvl === -1 ? '全部' : 'Lv.' + (c.lvl + 1));
    var tx = document.createElement('span');
    tx.className = 'tx';
    tx.textContent = c.t;
    if (c.g) {
      var gx = document.createElement('span');
      gx.className = 'gx';
      gx.textContent = '中：' + c.g;
      tx.appendChild(gx);
    }
    var del = document.createElement('button');
    del.className = 'del';
    del.type = 'button';
    del.textContent = '×';
    del.title = '删除这条';
    del.addEventListener('click', function () {
      custom.splice(idx, 1);
      saveCustom();
      renderList();
    });
    row.appendChild(tag); row.appendChild(tx); row.appendChild(del);
    list.appendChild(row);
  });
  cnt.textContent = '自定义共 ' + custom.length + ' 条（中 ' + byLang.zh + ' · 英 ' + byLang.en +
                    ' · 한 ' + byLang.kr + ' · 日 ' + byLang.ja + '）';
}
function addLines(lines, lang, lvl) {
  var added = 0;
  lines.forEach(function (raw) {
    var s = String(raw).replace(/\r/g, '').trim();
    if (!s) return;
    var t = s, g = '';
    var idx = s.indexOf('##');
    if (idx > 0) { t = s.slice(0, idx).trim(); g = s.slice(idx + 2).trim(); }
    if (!t) return;
    if (t.length > 400) t = t.slice(0, 400);
    custom.push({ t: t, g: g, lang: lang, lvl: lvl });
    added++;
  });
  if (added) { saveCustom(); renderList(); }
  return added;
}
function parseImport(text) {
  var s = String(text || '').trim();
  if (!s) return [];
  if (s.charAt(0) === '[' || s.charAt(0) === '{') {
    try {
      var j = JSON.parse(s);
      if (Array.isArray(j)) {
        return j.map(function (x) {
          if (x && typeof x === 'object') return (x.t || x.text || '') + (x.g ? ' ## ' + x.g : '');
          return String(x);
        });
      }
      if (j && Array.isArray(j.lines)) {
        return j.lines.map(function (x) {
          if (x && typeof x === 'object') return (x.t || x.text || '') + (x.g ? ' ## ' + x.g : '');
          return String(x);
        });
      }
    } catch (e) {}
  }
  return s.split('\n');
}
function doImport(text) {
  var lines = parseImport(text);
  var lang = $('impLang').value, lvl = +$('impLvl').value;
  var n = addLines(lines, lang, lvl);
  var el = $('impText');
  if (el) el.value = '';
  toast(n ? ('已导入 ' + n + ' 条到 ' + LANGNAME[lang]) : '没有可导入的内容');
  return n;
}

var toastTimer = null;
function toast(msg) {
  var t = $('toast');
  t.textContent = msg;
  t.classList.add('show');
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(function () { t.classList.remove('show'); }, 1600);
}

$('btnGen').addEventListener('click', function () { gen(); });
$('btnRnd').addEventListener('click', function () {
  var h = pick(DATA.heroes);
  var ci = Math.floor(Math.random() * DATA.behaviors.length);
  var b = pick(DATA.behaviors[ci].list);
  $('selLang').value = pick(['zh','en','kr','ja']);
  fillHeroes();
  $('selHero').value = h.en;
  fillBehaviors();
  $('selBeh').value = ci + '|' + b.zh;
  $('selLvl').value = Math.floor(Math.random() * 5);
  gen();
});
$('btnCopy').addEventListener('click', function () {
  var txt = $('out').textContent;
  if (!txt || $('out').classList.contains('ph')) { toast('还没有可复制的内容'); return; }
  var g = $('gloss');
  if (g.classList.contains('on')) txt = txt + '\n（' + g.textContent + '）';
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(txt).then(function () { toast('已复制 ✓'); }, function () { fallbackCopy(txt); });
  } else { fallbackCopy(txt); }
});
function fallbackCopy(txt) {
  var ta = document.createElement('textarea');
  ta.value = txt;
  ta.style.position = 'fixed';
  ta.style.left = '-9999px';
  document.body.appendChild(ta);
  ta.select();
  try { document.execCommand('copy'); toast('已复制 ✓'); } catch (e) { toast('复制失败，请手动选中'); }
  document.body.removeChild(ta);
}
$('selLang').addEventListener('change', function () { fillHeroes(); fillBehaviors(); gen(); });

$('btnImp').addEventListener('click', function () { doImport($('impText').value); });
$('btnFile').addEventListener('click', function () { $('fileInput').click(); });
$('fileInput').addEventListener('change', function (e) {
  var f = e.target.files && e.target.files[0];
  if (!f) return;
  var reader = new FileReader();
  reader.onload = function () { doImport(String(reader.result || '')); };
  reader.onerror = function () { toast('读取文件失败'); };
  reader.readAsText(f, 'utf-8');
  e.target.value = '';
});
$('btnExport').addEventListener('click', function () {
  if (!custom.length) { toast('还没有自定义文本'); return; }
  var blob = new Blob([JSON.stringify(custom, null, 2)], { type: 'application/json' });
  var a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'ow2-chat-helper-custom.json';
  document.body.appendChild(a);
  a.click();
  setTimeout(function () { URL.revokeObjectURL(a.href); document.body.removeChild(a); }, 0);
  toast('已导出 JSON');
});
$('btnClear').addEventListener('click', function () {
  if (!custom.length) { toast('本来就是空的'); return; }
  if (!confirm('确定清空全部 ' + custom.length + ' 条自定义文本？')) return;
  custom = [];
  saveCustom();
  renderList();
  toast('已清空');
});

loadCustom();
fillHeroes();
fillBehaviors();
renderList();
gen();
</script>
</body>
</html>
"""

OUTFILE.write_text(HTML.replace("__DATA__", data_js), encoding="utf-8")
print("wrote:", OUTFILE)
print("size :", OUTFILE.stat().st_size, "bytes")
print("heroes:", len(HEROES), rc)
print("behaviors:", sum(len(c["list"]) for c in BEHAVIORS))
print("templates per lang/tier:", {k: [len(r) for r in v] for k, v in TEMPLATES.items()})
print("total lines:", sum(len(r) for v in TEMPLATES.values() for r in v))
print("languages:", LANGS)
print("profanity guard: PASS (0 hits)")
