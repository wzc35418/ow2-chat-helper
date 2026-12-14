#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a single self-contained HTML file for the OW2 chat helper (v9).

v9
  * hero picker is an image grid (like the in-game hero select), 55 portraits
    embedded as base64 JPEG
  * four output slots at the bottom so you can prepare one line per teammate
  * per-hero high-frequency behaviours (4 each, ordered by likelihood) listed
    before the generic ones
  * template corpus expanded to 10 per tier (200 total)
"""
import json, pathlib, sys, re

HERE = pathlib.Path(__file__).resolve().parent
OUTDIR = HERE
OUTFILE = OUTDIR / "index.html"

sys.path.insert(0, str(HERE))
from hero_behaviors import HERO_BEHAVIORS  # noqa: E402

# ---------------------------------------------------------------- heroes
# (en, zh, ko, ja, role, slug)  -- 55 official heroes, 2026-12-12
HEROES = [
    ("Orisa",          "奥丽莎",    "오리사",            "オリーサ",             "tank", "orisa"),
    ("Zarya",          "查莉娅",    "자리야",            "ザリア",               "tank", "zarya"),
    ("Hazard",         "骇灾",      "해저드",            "ハザード",              "tank", "hazard"),
    ("Domina",         "金驭",      "도미나",            "ドミナ",               "tank", "domina"),
    ("Ramattra",       "拉玛刹",    "라마트라",           "ラマットラ",             "tank", "ramattra"),
    ("Reinhardt",      "莱因哈特",  "라인하르트",          "ラインハルト",            "tank", "reinhardt"),
    ("Roadhog",        "路霸",      "로드호그",           "ロードホッグ",            "tank", "roadhog"),
    ("Mauga",          "毛加",      "마우가",            "マウガ",               "tank", "mauga"),
    ("Doomfist",       "末日铁拳",  "둠피스트",           "ドゥームフィスト",         "tank", "doomfist"),
    ("Wrecking Ball",  "破坏球",    "레킹볼",            "レッキング・ボール",        "tank", "wrecking-ball"),
    ("Winston",        "温斯顿",    "윈스턴",            "ウィンストン",            "tank", "winston"),
    ("Sigma",          "西格玛",    "시그마",            "シグマ",               "tank", "sigma"),
    ("Junker Queen",   "渣客女王",  "정커퀸",            "ジャンカー・クイーン",      "tank", "junker-queen"),
    ("D.Mon",          "D.Mon",    "D.Mon",            "D.Mon",                "tank", "dmon"),
    ("D.Va",           "D.Va",     "D.Va",             "D.Va",                 "tank", "dva"),
    ("Emre",           "埃姆雷",    "엠레",             "エムレ",                "dps", "emre"),
    ("Ashe",           "艾什",      "애쉬",             "アッシュ",               "dps", "ashe"),
    ("Anran",          "安燃",      "안란",             "アンラン",               "dps", "anran"),
    ("Hanzo",          "半藏",      "한조",             "ハンゾー",               "dps", "hanzo"),
    ("Bastion",        "堡垒",      "바스티온",           "バスティオン",             "dps", "bastion"),
    ("Pharah",         "法老之鹰",  "파라",             "ファラ",                "dps", "pharah"),
    ("Freja",          "弗蕾娅",    "프레야",            "フレイヤ",               "dps", "freja"),
    ("Hudson",         "哈德逊",    "허드슨",            "ハドソン",               "dps", "hudson"),
    ("Widowmaker",     "黑百合",    "위도우메이커",        "ウィドウメイカー",          "dps", "widowmaker"),
    ("Echo",           "回声",      "에코",             "エコー",                "dps", "echo"),
    ("Cassidy",        "卡西迪",    "캐서디",            "キャスディ",              "dps", "cassidy"),
    ("Junkrat",        "狂鼠",      "정크랫",            "ジャンクラット",            "dps", "junkrat"),
    ("Tracer",         "猎空",      "트레이서",           "トレーサー",              "dps", "tracer"),
    ("Mei",            "美",        "메이",             "メイ",                 "dps", "mei"),
    ("Soldier: 76",    "士兵：76",  "솔저: 76",         "ソルジャー76",            "dps", "soldier-76"),
    ("Reaper",         "死神",      "리퍼",             "リーパー",               "dps", "reaper"),
    ("Shion",          "死怨",      "시온",             "シオン",                "dps", "shion"),
    ("Sojourn",        "索杰恩",    "소전",             "ソジョーン",              "dps", "sojourn"),
    ("Venture",        "探奇",      "벤처",             "ベンチャー",              "dps", "venture"),
    ("Torbjörn",       "托比昂",    "토르비욘",           "トールビョーン",            "dps", "torbjorn"),
    ("Sierra",         "西拉",      "시에라",            "シエラ",                "dps", "sierra"),
    ("Genji",          "源氏",      "겐지",             "ゲンジ",                "dps", "genji"),
    ("Vendetta",       "斩仇",      "벤데타",            "ヴェンデッタ",             "dps", "vendetta"),
    ("Symmetra",       "秩序之光",  "시메트라",           "シンメトラ",              "dps", "symmetra"),
    ("Ana",            "安娜",      "아나",             "アナ",                 "sup", "ana"),
    ("Baptiste",       "巴蒂斯特",  "바티스트",           "バティスト",              "sup", "baptiste"),
    ("Brigitte",       "布丽吉塔",  "브리기테",           "ブリギッテ",              "sup", "brigitte"),
    ("Zenyatta",       "禅雅塔",    "젠야타",            "ゼニヤッタ",              "sup", "zenyatta"),
    ("Jetpack Cat",    "飞天猫",    "제트팩 캣",          "ジェットパック・キャット",    "sup", "jetpack-cat"),
    ("Sombra",         "黑影",      "솜브라",            "ソンブラ",               "sup", "sombra"),
    ("Lúcio",          "卢西奥",    "루시우",            "ルシオ",                "sup", "lucio"),
    ("Moira",          "莫伊拉",    "모이라",            "モイラ",                "sup", "moira"),
    ("Mizuki",         "瑞稀",      "미즈키",            "ミズキ",                "sup", "mizuki"),
    ("Lifeweaver",     "生命之梭",  "라이프위버",          "ライフウィーバー",          "sup", "lifeweaver"),
    ("Mercy",          "天使",      "메르시",            "マーシー",               "sup", "mercy"),
    ("Wuyang",         "无漾",      "우양",             "ウーヤン",               "sup", "wuyang"),
    ("Kiriko",         "雾子",      "키리코",            "キリコ",                "sup", "kiriko"),
    ("Doctrine",       "血律",      "독트린",            "ドクトリン",              "sup", "doctrine"),
    ("Illari",         "伊拉锐",    "일라리",            "イラリー",               "sup", "illari"),
    ("Juno",           "朱诺",      "주노",             "ジュノ",                 "sup", "juno"),
]

ROLES = {
    "zh": {"tank": "坦克", "dps": "输出", "sup": "支援"},
    "en": {"tank": "Tank", "dps": "DPS", "sup": "Support"},
    "kr": {"tank": "돌격", "dps": "공격", "sup": "지원"},
    "ja": {"tank": "タンク", "dps": "ダメージ", "sup": "サポート"},
}

# ---------------------------------------------------------------- generic behaviours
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
        {"zh": "不切针对英雄",       "en": "never switching counters",       "kr": "카운터 픽 안 함",         "ja": "カウンターに変えない"},
        {"zh": "卡在出生点",        "en": "camping at spawn",               "kr": "스폰에 계속 머묾",         "ja": "スポーンに居座る"},
        {"zh": "金枪零伤害",        "en": "a golden gun and zero damage",    "kr": "황금 총에 딜 0",           "ja": "ゴールドガンでダメージ0"},
        {"zh": "奶量为零",          "en": "zero healing done",              "kr": "힐량 0",                  "ja": "ヒール量ゼロ"},
        {"zh": "挡奶挡弹挡路",       "en": "blocking heals and bullets",     "kr": "힐도 총알도 길도 막음",     "ja": "ヒールも弾も道も塞ぐ"},
        {"zh": "站着等死",          "en": "standing still to die",          "kr": "서서 죽기만 기다림",        "ja": "立ったまま死を待つ"},
        {"zh": "开团前先送",        "en": "dying just before the fight",     "kr": "교전 직전 사망",           "ja": "集団戦直前の死亡"},
    ]},
    {"cat": {"zh": "心态类", "en": "Mentality", "kr": "멘탈", "ja": "メンタル"}, "list": [
        {"zh": "挂机刷经验",        "en": "idling for XP",                 "kr": "경험치만 먹고 방치",     "ja": "経験値稼ぎで放置"},
        {"zh": "死了就挂",          "en": "AFK right after dying",         "kr": "죽고 나서 잠수",         "ja": "死んだら放置"},
        {"zh": "狂发快捷消息",       "en": "voice line spam",              "kr": "단축 메시지 도배",        "ja": "ボイスコマンド連打"},
        {"zh": "逆风就退",          "en": "leaving when it gets hard",     "kr": "불리해지면 퇴장",         "ja": "劣勢で退出"},
        {"zh": "摆烂不练",          "en": "coasting instead of practicing", "kr": "연습 없이 대충",        "ja": "練習なしの手抜き"},
    ]},
]

# ---------------------------------------------------------------- templates
TEMPLATES = {
    "zh": [
        ["{H}这{B}，说实话有点浪费这英雄了。",
         "看{H}整局在那儿{B}，我一开始以为是有战术的。",
         "{H}会{B}也算本事，就是这局用不上。",
         "{H}能{B}成这样我不意外，比分就是这么来的。",
         "{H}你要是少点{B}，这局真不至于这么难看。",
         "{H}这{B}，训练场应该没少去。",
         "{H}的{B}我看了三遍，还是没看懂在干什么。",
         "{H}这波{B}，队友血压应该比我高。",
         "{H}这{B}，队友没说什么已经算客气了。",
         "{H}的{B}，看一次就够了。"],
        ["{H}出了{B}这档事，我就不指望这局能赢了。",
         "{H}能一边{B}一边还有伤害，一心二用挺强。",
         "{H}的{B}是全队最稳定的输出，稳定拖后腿。",
         "{H}你{B}的时候，我在想你是不是进错游戏了。",
         "{H}这么{B}队友还没退，修养是真好。",
         "{H}把{B}玩成常规操作，这英雄是真白给你了。",
         "{H}整局就干一件事：{B}，还挺专注。",
         "{H}这么爱{B}，建议换个不需要赢的模式。",
         "{H}这么{B}，我都不好意思提醒你了。",
         "{H}的{B}，我都替你捏把汗。"],
        ["{H}这{B}能带崩全队，指挥能力不一般。",
         "{H}的{B}，让我重新认识了这英雄的下限。",
         "{H}用{B}证明了一件事：这英雄真挑人。",
         "{H}你{B}的水平，队友得练多久心态才顶得住。",
         "{H}这{B}，对面估计都在想这人怎么还没被换。",
         "{H}能把{B}打成常规，也算持之以恒。",
         "{H}这局唯一的贡献是{B}，还挺专一。",
         "{H}的{B}让我明白，有些人真的只是来凑人数的。",
         "{H}这{B}，我已经开始想换思路了。",
         "{H}的{B}，说实话挺考验队友的。"],
        ["{H}这{B}，写进反面教材都嫌误导新人。",
         "{H}能一直{B}还不觉得有问题，这心态我先服。",
         "{H}的{B}稳定到我开始怀疑这是不是设定。",
         "{H}你{B}的时候，队友的心跟着你一起没了。",
         "{H}这{B}，我这辈子第一次见英雄本尊会这么演。",
         "{H}能把{B}玩出艺术感，建议去申请个展位。",
         "{H}的{B}，我录下来都能当教学视频，反面那种。",
         "{H}这{B}持续一整局，我怀疑你根本不会别的。",
         "{H}的{B}，我怕写出来你会觉得我在针对你。",
         "{H}这么{B}，我建议队友先深呼吸。"],
        ["{H}能{B}到这个份上，这英雄怕是要跟你道歉。",
         "{H}的{B}已经超出了失误范畴，属于天赋。",
         "{H}用{B}把队友的希望全送走了，服务态度很好。",
         "{H}这{B}，我建议英雄本尊出面声明一下跟你不熟。",
         "{H}能这么稳定地{B}，对手都该谢谢你。",
         "{H}的{B}说明，这英雄在你手上是真的很努力了。",
         "{H}你{B}的时候，我感觉这局剧本已经写完了。",
         "{H}这{B}，我赢了你都算我欺负人。",
         "{H}的{B}已经到顶了，剩下的交给队友的涵养。",
         "{H}这{B}，我都不忍心再说什么了。"],
    ],
    "en": [
        [("{H} doing {B} kind of wastes the hero, honestly.", "{H} 干 {B} 这事，说实话有点浪费这英雄。"),
         ("Watching {H} with {B}, I assumed there was a plan.", "看 {H} 那么 {B}，我以为是有计划的。"),
         ("{H} and {B} is a skill. Just not one this game needed.", "{H} 加 {B} 也算本事，只是这局用不上。"),
         ("{H} doing {B} explains the scoreline.", "{H} 在那儿 {B}，比分就说得通了。"),
         ("Less {B} on {H} and this might have been a game.", "{H} 少点 {B}，这局还能打。"),
         ("{H} with {B} — the practice range is showing.", "{H} 这 {B}，训练场的痕迹挺明显。"),
         ("I rewatched {H} doing {B}. Still no idea.", "{H} 那波 {B} 我看了三遍，还是没懂。"),
         ("{H} on {B} is doing numbers to my blood pressure.", "{H} 这么 {B}，我血压数据挺好看。"),
         ("{H} doing {B} — your team is being very polite about it.", "{H} 这么 {B}，队友没说话已经很客气了。"),
         ("I've seen {H} with {B} once. Once was enough.", "{H} 的 {B}，看一次就够了。")],
        [("Once {H} started {B}, the outcome was decided.", "{H} 一开始 {B}，结果就定了。"),
         ("{H} managed {B} and damage at once. Impressive multitasking.", "{H} 一边 {B} 一边还有伤害，一心二用挺强。"),
         ("{H} with {B} is the most consistent thing on this team.", "{H} 的 {B} 是全队最稳定的输出，稳定拖后腿。"),
         ("When {H} does {B}, I check if you queued the right game.", "{H} 那么 {B}，我怀疑你进错游戏了。"),
         ("{H} on {B} and nobody left — that's restraint.", "{H} 这么 {B} 队友还没退，修养真好。"),
         ("{H} has {B} down to a routine. Shame about the hero.", "{H} 把 {B} 玩成常规操作，这英雄真白给了。"),
         ("{H} does exactly one thing all game: {B}. Focused, at least.", "{H} 整局就干一件事：{B}，还挺专注。"),
         ("{H} loves {B} this much, try a mode where winning doesn't matter.", "{H} 这么爱 {B}，去玩个不用赢的模式吧。"),
         ("{H} doing {B} and I'm too embarrassed to point it out.", "{H} 这么 {B}，我都不好意思提醒了。"),
         ("{H} on {B} — I'm sweating on your behalf.", "{H} 的 {B}，我都替你捏把汗。")],
        [("{H} with {B} took the whole team down. That's leadership.", "{H} 这 {B} 能带崩全队，领导力不一般。"),
         ("{H} doing {B} redefined the hero's floor for me.", "{H} 的 {B}，让我重新认识了这英雄的下限。"),
         ("{H} on {B} proves one thing: the hero picks its players.", "{H} 用 {B} 证明了这英雄挑人。"),
         ("{H} doing {B} all game — your team has serious mental.", "{H} 整局 {B}，你队友心态是真好。"),
         ("{H} with {B} and the enemy must wonder why nobody swapped you.", "{H} 这么 {B}，对面都纳闷怎么没人换你。"),
         ("{H} made {B} standard procedure. Consistency.", "{H} 把 {B} 打成常规操作，挺坚持。"),
         ("{H} contributed exactly {B}. Very single-minded.", "{H} 唯一的贡献就是 {B}，很专一。"),
         ("{H} doing {B} confirms some people are here to fill a slot.", "{H} 这么 {B}，说明有些人真就是来凑人数的。"),
         ("{H} with {B}, and I'm already thinking about a plan B.", "{H} 这 {B}，我已经在想备用方案了。"),
         ("{H} doing {B} is a real test for the rest of the team.", "{H} 的 {B}，挺考验队友的。")],
        [("{H} doing {B} is a bad example even for a bad example.", "{H} 这 {B}，当反面教材都嫌误导人。"),
         ("{H} keeps {B} and sees nothing wrong. Confidence respected.", "{H} 一直 {B} 还不觉得有问题，这自信我服。"),
         ("{H} with {B} is so consistent I suspect it's a setting.", "{H} 的 {B} 稳定到我怀疑是设定。"),
         ("When {H} does {B}, the team's hope goes with it.", "{H} 一 {B}，队友的希望跟着走了。"),
         ("{H} with {B} is the first time I've seen a hero throw itself.", "{H} 这 {B}，我第一次见英雄本尊在演。"),
         ("{H} made {B} art. Frame it.", "{H} 把 {B} 玩成艺术了，可以裱起来。"),
         ("I could record {H} doing {B} as a tutorial. The cautionary kind.", "{H} 那 {B} 能录成教学，反面那种。"),
         ("{H} did {B} the entire game. Do you know anything else?", "{H} 整局都在 {B}，你会别的吗？"),
         ("{H} with {B} — I'm worried this will sound personal.", "{H} 的 {B}，我怕写出来你会觉得我在针对你。"),
         ("{H} doing {B} this much — your team should breathe first.", "{H} 这么 {B}，建议队友先深呼吸。")],
        [("{H} doing {B} this well — the hero should apologize.", "{H} 能 {B} 到这份上，英雄该道歉了。"),
         ("{H} with {B} is past mistakes. That's talent.", "{H} 的 {B} 已经超越失误，属于天赋。"),
         ("{H} used {B} to escort the team's hopes out. Great service.", "{H} 用 {B} 把队友的希望全送走了，服务挺好。"),
         ("{H} with {B} like that — the hero should deny knowing you.", "{H} 这 {B}，英雄本尊该声明跟你不熟。"),
         ("{H} so reliably doing {B} — the enemy should thank you.", "{H} 这么稳定地 {B}，对面该谢谢你。"),
         ("{H} on {B} means the hero is doing its best with what it has.", "{H} 的 {B} 说明英雄在你手上已经很努力了。"),
         ("Once {H} started {B}, the script was written.", "{H} 一 {B}，这局剧本就写完了。"),
         ("{H} with {B} — if I win now it's bullying.", "{H} 这 {B}，我现在赢了算欺负人。"),
         ("{H} with {B} is maxed out. The rest is your team's patience.", "{H} 的 {B} 已经到顶了，剩下的交给队友的涵养。"),
         ("{H} doing {B} — I'm out of things to say.", "{H} 这 {B}，我都不忍心再说什么了。")],
    ],
    "kr": [
        [("{H}의 {B}, 솔직히 영웅이 아깝다.", "{H} 这么 {B}，说实话挺浪费这英雄。"),
         ("{H}, {B} 하는 걸 보면서 계획이 있는 줄 알았어.", "看 {H} 那样 {B}，我以为是有计划的。"),
         ("{H}에 {B} — 이것도 능력인데, 이 판엔 필요 없는 능력.", "{H} 加 {B} 也算本事，这局用不上。"),
         ("{H}, {B} 하니까 왜 점수가 저런지 이해되네.", "{H} 这么 {B}，比分就懂了。"),
         ("{H}의 {B}만 줄였어도 이 판은 해볼 만했어.", "{H} 的 {B} 少点，这局还能打。"),
         ("{H}의 {B}, 연습장 냄새가 나네.", "{H} 这 {B}，一股训练场味。"),
         ("{H}의 {B}, 세 번 봤는데 아직도 모르겠어.", "{H} 那 {B} 我看了三遍还没懂。"),
         ("{H}, {B} 하니까 내 혈압이 아주 건강해.", "{H} 这么 {B}，我血压特别健康。"),
         ("{H}의 {B}, 팀이 조용한 게 이미 다행이야.", "{H} 的 {B}，队友没出声已经算好了。"),
         ("{H}의 {B}, 한 번만 봐도 충분해.", "{H} 的 {B}，看一次就够了。")],
        [("{H}의 {B}, 그게 시작된 순간 결과는 정해졌어.", "{H} 的 {B} 一开始，结果就定了。"),
         ("{H}, {B} 하면서 딜도 넣었어. 멀티태스킹 대단해.", "{H} 一边 {B} 一边还有伤害，一心二用厉害。"),
         ("{H}의 {B}, 이 팀에서 제일 안정적이야. 안정적으로 발목 잡는 거.", "{H} 的 {B} 是全队最稳的，稳定拖后腿。"),
         ("{H}, {B} 하는 거 보면 게임을 잘못 켠 것 같아.", "{H} 那么 {B}，像开错游戏了。"),
         ("{H}, 이렇게 {B} 하는데 아무도 안 나갔다는 게 신기해.", "{H} 这么 {B} 还没人退，挺神奇。"),
         ("{H}의 {B}, 이제 일상이야. 영웅이 아깝다.", "{H} 的 {B} 已经日常了，英雄可惜了。"),
         ("{H}, 한 판 내내 {B}만 해. 집중력은 좋네.", "{H} 整局只干 {B}，专注力不错。"),
         ("{H}, {B} 좋아하는 만큼 이기는 건 상관없는 모드로 가.", "{H} 这么爱 {B}，去玩不用赢的模式吧。"),
         ("{H}, 이렇게 {B} 하는데 알려주기 미안하다.", "{H} 这么 {B}，我都不好意思提醒。"),
         ("{H}의 {B}, 내가 대신 식은땀 난다.", "{H} 的 {B}，我都替你冒冷汗。")],
        [("{H}의 {B} 하나로 팀 전체가 같이 내려갔어. 지휘력 대단해.", "{H} 光凭 {B} 就把全队带崩了，指挥力真强。"),
         ("{H}의 {B} 덕분에 이 영웅의 하한선을 알게 됐어.", "靠 {H} 的 {B}，我认识了这英雄的下限。"),
         ("{H}의 {B}, 그게 증명하는 건 하나야. 영웅이 사람을 가린다는 것.", "{H} 的 {B} 证明一件事：英雄挑人。"),
         ("{H}, {B} 하는 동안 팀 멘탈이 버틴 게 대단해.", "{H} 一直 {B} 队友心态还能撑，厉害。"),
         ("{H}의 {B}, 그걸 보면 상대도 왜 안 바꾸는지 궁금할 거야.", "{H} 这么 {B}，对面也纳闷为什么不换人。"),
         ("{H}, {B} — 그걸 표준 절차로 만들었어. 꾸준함이야.", "{H} 把 {B} 变成标准流程了，很坚持。"),
         ("{H}의 이번 판 기여는 {B} 하나뿐이야. 아주 일관돼.", "{H} 这局的贡献只有 {B}，很一致。"),
         ("{H}의 {B}, 그걸 보면 어떤 사람은 인원 채우러 온 게 맞아.", "{H} 这 {B} 说明有些人就是来凑人数的。"),
         ("{H}의 {B}, 이제 다른 방법을 생각해야겠어.", "{H} 这 {B}，我得想别的办法了。"),
         ("{H}의 {B}, 팀 전체를 시험하는 중이네.", "{H} 的 {B}，在考验整个队。")],
        [("{H}의 {B}, 반면교사로도 부적절해. 신인을 잘못 가르쳐.", "{H} 的 {B} 当反面教材都不合适，会教坏新人。"),
         ("{H}, 계속 {B} 하면서 아무 문제 없다고 생각해. 배짱은 인정.", "{H} 一直 {B} 还觉得没问题，胆量我认。"),
         ("{H}의 {B}, 너무 일정해서 이게 설정인가 싶어.", "{H} 的 {B} 太稳定了，我怀疑是设定。"),
         ("{H}, {B} 하는 순간 팀의 희망도 같이 나갔어.", "{H} 一 {B}，队友的希望也走了。"),
         ("{H}의 {B}, 영웅 본인이 연기하는 걸 처음 봤어.", "{H} 这 {B}，我第一次见英雄本尊在演。"),
         ("{H}, {B} — 그걸 예술로 만들었어. 액자에 넣어도 돼.", "{H} 把 {B} 做成艺术了，可以裱起来。"),
         ("{H}의 {B}, 교재로 쓸 수 있어. 반면교사로.", "{H} 的 {B} 能当教材，反面那种。"),
         ("{H}, 한 판 내내 {B}만 했어. 다른 건 할 줄 알아?", "{H} 整局都在 {B}，别的会吗？"),
         ("{H}의 {B}, 이 말을 하면 기분 나쁠 수도 있겠다.", "{H} 的 {B}，说出来你可能不高兴。"),
         ("{H}, 이렇게 {B} 하니 팀이 먼저 숨을 쉬어야겠어.", "{H} 这么 {B}，队友得先深呼吸。")],
        [("{H}, 이 정도로 {B} 하다니, 영웅이 사과해야 해.", "{H} 能 {B} 到这份上，英雄该道歉。"),
         ("{H}의 {B}, 실수 단계를 넘었어. 재능이야.", "{H} 的 {B} 超过失误范畴了，是天赋。"),
         ("{H}, {B} — 그걸로 팀의 희망을 전부 배웅했어. 서비스 정신 좋네.", "{H} 用 {B} 把队友的希望全送走了，服务精神真好。"),
         ("{H}, 그 {B}… 영웅 본인이 너랑 모른다고 해야겠다.", "{H}，那 {B}… 英雄本尊得说不认识你。"),
         ("{H}, 이렇게 안정적으로 {B} 하니 상대가 고마워해야 해.", "{H} 这么稳定地 {B}，对面该谢谢你。"),
         ("{H}의 {B}, 그걸 보면 영웅이 가진 걸 다 쓰고 있는 거야.", "{H} 的 {B} 说明英雄已经尽力了。"),
         ("{H}의 {B}, 그게 나온 순간 대본이 완성됐어.", "{H} 的 {B} 一出来，剧本就写完了。"),
         ("{H}의 {B}… 이 상태로 이기면 내가 괴롭히는 거지.", "{H} 这 {B}… 这样赢了算我欺负人。"),
         ("{H}의 {B}, 이미 한계치야. 나머지는 팀 인내심이다.", "{H} 的 {B} 到顶了，剩下看队友涵养。"),
         ("{H}의 {B}… 이제 할 말이 없다.", "{H} 这 {B}… 我没什么好说的了。")],
    ],
    "ja": [
        [("{H}が{B}、正直ヒーローがもったいない。", "{H} 这么 {B}，说实话浪费英雄。"),
         ("{H}の{B}を見て、作戦があるのかと思った。", "看 {H} 那样 {B}，我以为有战术。"),
         ("{H}に{B}、これも技術だね。この試合に要らない技術。", "{H} 加 {B} 也是技术，这局用不上的技术。"),
         ("{H}の{B}のおかげでスコアが納得できる。", "{H} 那么 {B}，比分就说得通。"),
         ("{H}の{B}さえ減らせば、この試合は成立してた。", "{H} 的 {B} 少点，这局还能打。"),
         ("{H}の{B}、練習場の匂いがする。", "{H} 这 {B}，有训练场味。"),
         ("{H}の{B}を三回見たけど、まだ分からない。", "{H} 那 {B} 我看三遍还没懂。"),
         ("{H}の{B}のたびに、血圧がとても健康になる。", "{H} 每次 {B}，我血压特别健康。"),
         ("{H}の{B}、チームが黙ってるだけでも寛容だね。", "{H} 的 {B}，队友没吭声已经很客气了。"),
         ("{H}の{B}、一回見れば十分。", "{H} 的 {B}，看一次就够了。")],
        [("{H}の{B}が始まった瞬間、結果は決まってた。", "{H} 的 {B} 一开始，结果就定了。"),
         ("{H}は{B}とダメージを同時にやってた。器用だね。", "{H} 一边 {B} 一边还有伤害，真灵巧。"),
         ("{H}の{B}はこのチームで一番安定してる。安定して足を引っ張る。", "{H} 的 {B} 是全队最稳的，稳定拖后腿。"),
         ("{H}の{B}を見ると、ゲーム間違えたのかと思う。", "{H} 那么 {B}，像选错游戏。"),
         ("{H}の{B}がこれだけなのに、誰も抜けなかったのが不思議。", "{H} 这么 {B} 还没人退，真奇怪。"),
         ("{H}の{B}はもう日常だね。ヒーローがかわいそう。", "{H} 的 {B} 已经日常了，英雄可怜。"),
         ("{H}は一試合ずっと{B}だけ。集中力はいいね。", "{H} 整局只 {B}，专注力不错。"),
         ("{H}がそこまで{B}好きなら、勝敗が要らないモードへどうぞ。", "{H} 这么爱 {B}，去玩不用赢的模式吧。"),
         ("{H}がそう{B}、指摘するのも気が引ける。", "{H} 这么 {B}，我都不好意思提醒。"),
         ("{H}の{B}、こっちが冷や汗だよ。", "{H} 的 {B}，我都替你冒冷汗。")],
        [("{H}の{B}ひとつでチームごと落ちた。指揮能力すごいね。", "{H} 光靠 {B} 就把全队带崩了，指挥力真强。"),
         ("{H}の{B}のおかげで、このヒーローの下限を知った。", "靠 {H} 的 {B}，我知道了这英雄的下限。"),
         ("{H}の{B}が証明したのは一つ。ヒーローは人を選ぶ。", "{H} 的 {B} 证明一件事：英雄挑人。"),
         ("{H}が{B}を続けてる間、チームのメンタルが持ったのがすごい。", "{H} 一直 {B} 队友心态还能撑，厉害。"),
         ("{H}の{B}を見て、敵もなぜ交代しないのか不思議だろうね。", "{H} 这么 {B}，对面也纳闷为什么不换人。"),
         ("{H}は{B}を標準手順にした。継続は力だね。", "{H} 把 {B} 变成标准流程了，坚持就是力量。"),
         ("{H}のこの試合の貢献は{B}だけ。とても一貫してる。", "{H} 这局的贡献只有 {B}，非常一致。"),
         ("{H}の{B}を見ると、人数合わせで来た人もいるんだね。", "{H} 这 {B} 说明有些人是来凑人数的。"),
         ("{H}の{B}を見て、別の手を考え始めた。", "{H} 这 {B}，我开始想别的办法了。"),
         ("{H}の{B}、チーム全員が試されてるね。", "{H} 的 {B}，全队在受考验。")],
        [("{H}の{B}は反面教師としても不適切。新人を間違って育てる。", "{H} 的 {B} 当反面教材都不合适，会教坏新人。"),
         ("{H}は{B}を続けながら何も問題ないと思ってる。度胸は認める。", "{H} 一直 {B} 还觉得没问题，胆量我认。"),
         ("{H}の{B}が整いすぎて、これ設定なんじゃないかと思う。", "{H} 的 {B} 太整齐了，我怀疑是设定。"),
         ("{H}の{B}が出た瞬間、チームの希望も一緒に出て行った。", "{H} 一 {B}，队友的希望也一起走了。"),
         ("{H}の{B}、ヒーロー本人が演技してるのを初めて見た。", "{H} 这 {B}，我第一次见英雄本尊在演。"),
         ("{H}は{B}を芸術にした。額に入れてもいい。", "{H} 把 {B} 变成艺术了，可以装裱。"),
         ("{H}の{B}は教材にできる。反面教師として。", "{H} 的 {B} 能当教材，反面例子。"),
         ("{H}は一試合ずっと{B}だけだった。他にできることある？", "{H} 整局都在 {B}，还会别的吗？"),
         ("{H}の{B}、書くと気を悪くするかもね。", "{H} 的 {B}，写出来你可能不高兴。"),
         ("{H}がこれだけ{B}なら、チームはまず深呼吸。", "{H} 这么 {B}，队友得先深呼吸。")],
        [("{H}がここまで{B}なら、ヒーローが謝るべきだね。", "{H} 能 {B} 到这份上，英雄该道歉。"),
         ("{H}の{B}はミスの範囲を超えてる。才能だよ。", "{H} 的 {B} 超出失误范围了，是才能。"),
         ("{H}が{B}でチームの希望を全部見送った。サービス精神いいね。", "{H} 用 {B} 把队友的希望全送走了，服务精神真好。"),
         ("{H}、その{B}…ヒーロー本人が君と知り合いじゃないと言うべきだ。", "{H}，那 {B}… 英雄本尊得说不认识你。"),
         ("{H}がこれだけ安定して{B}なら、敵が感謝すべきだ。", "{H} 这么稳定 {B}，对面该感谢你。"),
         ("{H}の{B}を見ると、ヒーローは持てる力を全部使ってる。", "{H} 这 {B} 说明英雄把能用的都用了。"),
         ("{H}の{B}、それが始まった瞬間に台本は完成してた。", "{H} 的 {B} 一开始，剧本就完成了。"),
         ("{H}の{B}…この状態で勝ったら、僕が虐めてるだけだ。", "{H} 这 {B}… 这样赢了就成我欺负人了。"),
         ("{H}の{B}はもう限界値。あとはチームの忍耐だね。", "{H} 的 {B} 到顶了，剩下看队友涵养。"),
         ("{H}の{B}…もう言うことがない。", "{H} 这 {B}… 我没话说了。")],
    ],
}

LANGS = ["zh", "en", "kr", "ja"]
TIER = 10

# ---------------------------------------------------------------- loading
portraits = json.loads((HERE / "_portraits.json").read_text(encoding="utf-8"))
assert len(portraits) == 55, len(portraits)

# ---------------------------------------------------------------- validate
assert len(HEROES) == 55, len(HEROES)
rc = {}
for h in HEROES:
    assert len(h) == 6, h
    rc[h[4]] = rc.get(h[4], 0) + 1
    assert h[5] in portraits, (h[0], h[5], "no portrait")
assert rc == {"tank": 15, "dps": 24, "sup": 16}, rc
assert len(BEHAVIORS) == 3 and sum(len(c["list"]) for c in BEHAVIORS) == 23

assert set(HERO_BEHAVIORS) == {h[0] for h in HEROES}, "hero behaviour keys mismatch"
for en, rows in HERO_BEHAVIORS.items():
    assert len(rows) == 4, (en, len(rows))
    for r in rows:
        assert len(r) == 4 and all(r), (en, r)

for lang in LANGS:
    assert len(TEMPLATES[lang]) == 5, (lang, len(TEMPLATES[lang]))
    for i, row in enumerate(TEMPLATES[lang]):
        assert len(row) == TIER, (lang, i, len(row))

for c in BEHAVIORS:
    for k in LANGS:
        assert k in c["cat"], (k, c["cat"])
    for b in c["list"]:
        for k in LANGS:
            assert b.get(k), b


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
                # with the *Chinese* hero/behaviour name so the reader knows the subject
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
    "死ね", "クソ", "バカ野郎", "きもい", "消えろ", "氏ね", "ゴミ",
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
for en, rows in HERO_BEHAVIORS.items():
    for r in rows:
        for s in r:
            for b in BANNED:
                if b in s.lower():
                    hits.append(("hbeh", en, b, s))

if hits:
    print("!! 禁用词命中，停止构建:", hits, file=sys.stderr)
    sys.exit(1)


# ---------------------------------------------------------------- data pack
def tidy_gloss(g):
    """Chinese glosses read wrong with spaces around the inserted names."""
    if not g:
        return g
    for ph in ("{H}", "{B}", "{R}"):
        g = g.replace(" " + ph, ph).replace(ph + " ", ph)
    return g


packed = {
    "heroes": [
        {"role": r, "en": en, "zh": zh, "kr": ko, "ja": ja, "slug": slug}
        for (en, zh, ko, ja, r, slug) in HEROES
    ],
    "behaviors": [
        {"cat": c["cat"],
         "list": [{"zh": b["zh"], "en": b["en"], "kr": b["kr"], "ja": b["ja"]} for b in c["list"]]}
        for c in BEHAVIORS
    ],
    "hbeh": {en: [list(r) for r in rows] for en, rows in HERO_BEHAVIORS.items()},
    "templates": {
        lang: {"levels": [[{"t": text_of(t), "g": tidy_gloss(gloss_of(t))} for t in row]
                          for row in TEMPLATES[lang]]}
        for lang in LANGS
    },
    "roles": ROLES,
    "portraits": portraits,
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
html,body{margin:0}
body{font-family:'Segoe UI','Microsoft YaHei','Malgun Gothic','Yu Gothic',system-ui,sans-serif;
 background:radial-gradient(1100px 520px at 72% -8%,#242c52 0%,transparent 62%),var(--bg);color:var(--txt)}
.wrap{max-width:980px;margin:0 auto;padding:26px 16px 70px}
h1{font-size:23px;margin:0 0 6px;letter-spacing:.5px}
h1 span{color:var(--acc)}
.sub{color:var(--mut);font-size:13px;line-height:1.7;margin:0 0 18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin-bottom:14px}
.card.tight{padding:10px 12px}
.hd{display:flex;align-items:baseline;justify-content:space-between;margin:0 0 10px}
.hd b{font-size:13px;color:var(--txt);font-weight:600}
.hd em{font-style:normal;font-size:12px;color:var(--acc)}
.hgrp{margin:0 0 6px}
.hgrp:last-child{margin-bottom:0}
.gname{font-size:10px;color:var(--mut);margin:0 0 3px;letter-spacing:.5px;line-height:1.4}
.hgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(30px,1fr));gap:2px}
.hcell{display:flex;align-items:center;justify-content:center;padding:2px;
 border:1px solid transparent;border-radius:7px;cursor:pointer;background:transparent;font:inherit;color:inherit}
.hcell:hover{background:#1f2337}
.hcell.on{border-color:var(--acc);background:#232840}
.hcell img{width:26px;height:26px;border-radius:5px;display:block}
.grid{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:12px}
@media(max-width:640px){.grid{grid-template-columns:1fr}}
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
.row .btn{flex:1.6}
.row button{flex:1}
.slots{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}
@media(max-width:640px){.slots{grid-template-columns:1fr}}
.slot{background:var(--card);border:1px solid var(--line);border-radius:13px;padding:12px;
 min-height:134px;display:flex;flex-direction:column;cursor:pointer;transition:.15s}
.slot.on{border-color:var(--acc);box-shadow:0 0 0 1px var(--acc)}
.slot-hd{display:flex;align-items:center;gap:8px;margin-bottom:8px;min-height:22px}
.slot-no{width:19px;height:19px;flex:none;border-radius:6px;background:var(--card2);border:1px solid var(--line);
 font-size:11px;color:var(--mut);display:flex;align-items:center;justify-content:center}
.slot.on .slot-no{background:var(--acc);border-color:var(--acc);color:#231700;font-weight:700}
.slot-hd img{width:22px;height:22px;border-radius:6px;display:none}
.slot-hd.has img{display:block}
.slot-hn{font-size:12px;color:var(--acc);display:none}
.slot-hd.has .slot-hn{display:inline}
.slot-mt{font-size:11px;color:var(--mut);display:none;margin-left:auto}
.slot-hd.has .slot-mt{display:inline}
.slot-tx{flex:1;font-size:14.5px;line-height:1.75;white-space:pre-wrap;word-break:break-word;color:var(--txt)}
.slot-tx.ph{color:var(--mut);font-size:12.5px}
.slot-g{margin-top:7px;padding-top:7px;border-top:1px dashed var(--line);
 font-size:12px;line-height:1.6;color:var(--mut)}
.slot-btns{display:flex;gap:6px;margin-top:9px}
.slot-btns button{flex:1;font-size:12px;padding:6px 4px}
.slot-btns .clr{flex:0 0 56px;color:#ff6b81}
details summary{cursor:pointer;font-size:14px;color:var(--acc);outline:none;user-select:none}
details summary::marker{color:var(--mut)}
.dbody{margin-top:14px}
textarea{resize:vertical;min-height:92px;line-height:1.6;font-size:13px}
.hint{font-size:12px;color:var(--mut);line-height:1.7;margin:8px 0 10px}
.hint code{background:var(--card2);border:1px solid var(--line);border-radius:4px;padding:1px 5px;font-size:11px}
.imrow{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.imrow button{flex:1;min-width:110px;font-size:13px;padding:9px}
.imrow select{flex:1;min-width:110px;width:auto}
.list{margin-top:12px;max-height:200px;overflow:auto;border:1px solid var(--line);border-radius:9px;display:none}
.list.on{display:block}
.item{display:flex;gap:8px;align-items:flex-start;padding:7px 10px;border-bottom:1px solid var(--line);font-size:13px;line-height:1.5}
.item:last-child{border-bottom:none}
.item .tag{flex:none;font-size:11px;color:var(--mut);background:var(--card2);border:1px solid var(--line);border-radius:5px;padding:1px 6px;margin-top:1px}
.item .tx{flex:1;word-break:break-word}
.item .gx{display:block;color:var(--mut);font-size:11px;margin-top:2px}
.item .del{flex:none;background:none;border:none;color:#ff6b81;cursor:pointer;font-size:15px;padding:0 4px;line-height:1}
.cnt{font-size:12px;color:var(--mut);margin-top:8px}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:var(--ok);color:#0c2013;
 padding:8px 18px;border-radius:99px;font-size:13px;opacity:0;transition:.25s;pointer-events:none;z-index:9}
.toast.show{opacity:1}
footer{margin-top:24px;font-size:12px;color:var(--mut);line-height:1.8;text-align:center}
</style>
</head>
<body>
<div class="wrap">
  <h1>OW2 <span>交流</span>小助手</h1>
  <p class="sub">
    点英雄 → 选行为 → 选语言 → 选交流等级 → 生成。<b>下面四格各自记住自己的英雄 / 行为 / 语言 / 等级</b>，点哪格就切到哪一位队友，不用重新选。
    <b>不含任何脏话、人身攻击或歧视性内容</b>；四种语言各写各的，非中文句子下方会显示中文意思。
  </p>

  <div class="card tight">
    <div class="hd"><b>选英雄</b><em id="heroCur">未选择</em></div>
    <div id="heroGrid"></div>
  </div>

  <div class="card">
    <div class="grid">
      <div><label for="selBeh">局内行为（这个英雄的高频操作排前面）</label><select id="selBeh"></select></div>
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
    <button class="btn" id="btnGen">生成到第 1 格</button>
    <button id="btnRnd">随机</button>
    <button id="btnClearAll">清空四格</button>
  </div>

  <div class="slots" id="slots"></div>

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
    纯前端单文件 · 数据保存在浏览器本地（localStorage）· 不上传任何内容<br>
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
var curHero = null;
var slots = [null, null, null, null];
var active = 0;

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
function heroLabel(h, lang) {
  var zh = h.zh || h.en;
  if (lang === 'zh') return zh;
  var loc = heroName(h, lang);
  return loc === zh ? zh : zh + ' · ' + loc;
}
function heroOf(en) {
  return DATA.heroes.filter(function (h) { return h.en === en; })[0] || null;
}

function renderHeroGrid() {
  var box = $('heroGrid');
  box.innerHTML = '';
  ['tank','dps','sup'].forEach(function (role) {
    var members = DATA.heroes.filter(function (h) { return h.role === role; });
    if (!members.length) return;
    var g = document.createElement('div');
    g.className = 'hgrp';
    var t = document.createElement('div');
    t.className = 'gname';
    t.textContent = roleLabel('zh', role) + ' · ' + members.length;
    g.appendChild(t);
    var grid = document.createElement('div');
    grid.className = 'hgrid';
    members.forEach(function (h) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'hcell' + (h.en === curHero ? ' on' : '');
      b.title = h.zh;
      var img = document.createElement('img');
      img.src = DATA.portraits[h.slug] || '';
      img.alt = h.zh;
      img.loading = 'lazy';
      b.appendChild(img);
      b.addEventListener('click', function () { selectHero(h.en); });
      grid.appendChild(b);
    });
    g.appendChild(grid);
    box.appendChild(g);
  });
  var cur = heroOf(curHero);
  $('heroCur').textContent = cur ? ('当前：' + cur.zh) : '未选择';
}

function selectHero(en) {
  curHero = en;
  renderHeroGrid();
  fillBehaviors();
}

function behValue(kind, a, b) { return kind + '|' + a + '|' + b; }

function fillBehaviors() {
  var sel = $('selBeh');
  var lang = curLang();
  var prev = sel.value;
  sel.innerHTML = '';

  var hb = (curHero && DATA.hbeh[curHero]) || [];
  if (hb.length) {
    var og = document.createElement('optgroup');
    og.label = '这个英雄的高频操作（最可能先要说的）';
    hb.forEach(function (r, i) {
      var o = document.createElement('option');
      o.value = behValue('h', i, '');
      var loc = r[lang === 'en' ? 1 : lang === 'kr' ? 2 : lang === 'ja' ? 3 : 0];
      o.textContent = (lang === 'zh') ? r[0] : (r[0] + ' · ' + loc);
      og.appendChild(o);
    });
    sel.appendChild(og);
  }

  DATA.behaviors.forEach(function (c, gi) {
    var og = document.createElement('optgroup');
    og.label = '通用 · ' + (c.cat.zh || '') + (lang === 'zh' ? '' : ' · ' + (c.cat[lang] || ''));
    c.list.forEach(function (b, bi) {
      var o = document.createElement('option');
      o.value = behValue('g', gi, bi);
      var loc = b[lang] || b.zh;
      o.textContent = (lang === 'zh') ? b.zh : (b.zh + ' · ' + loc);
      og.appendChild(o);
    });
    sel.appendChild(og);
  });

  if (prev) {
    var ok = Array.prototype.some.call(sel.options, function (o) { return o.value === prev; });
    if (ok) sel.value = prev;
  }
}

function behOf(value) {
  var p = (value || '').split('|');
  if (p[0] === 'h') {
    var r = (DATA.hbeh[curHero] || [])[+p[1]];
    if (r) return { zh: r[0], en: r[1], kr: r[2], ja: r[3] };
  } else if (p[0] === 'g') {
    var c = DATA.behaviors[+p[1]];
    if (c) return c.list[+p[2]] || c.list[0];
  }
  return DATA.behaviors[0].list[0];
}
function behName(b, lang) { return b[lang] || b.zh; }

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
  return s.replace(/(^|[.!?]\s+)([a-z])/g, function (m, p, c) { return p + c.toUpperCase(); });
}

function buildLine() {
  var lang = curLang(), lvl = +$('selLvl').value;
  var hero = heroOf(curHero) || DATA.heroes[0];
  var behKey = $('selBeh').value;
  var beh = behOf(behKey);
  var item = pick(pool(lang, lvl));
  var HN = heroName(hero, lang), BN = behName(beh, lang), RN = roleLabel(lang, hero.role);
  var out = item.t.split('{H}').join(HN).split('{B}').join(BN).split('{R}').join(RN);
  out = tidySentence(out);
  var g = '';
  if (lang !== 'zh' && item.g) {
    g = item.g.split('{H}').join(hero.zh)
                 .split('{B}').join(beh.zh)
                 .split('{R}').join(roleLabel('zh', hero.role));
  }
  return { hero: hero.en, behKey: behKey, text: out, gloss: g, lang: lang, lvl: lvl, beh: beh.zh };
}

function renderSlots() {
  var box = $('slots');
  box.innerHTML = '';
  slots.forEach(function (s, i) {
    var d = document.createElement('div');
    d.className = 'slot' + (i === active ? ' on' : '');
    var hd = document.createElement('div');
    hd.className = 'slot-hd' + (s ? ' has' : '');
    var no = document.createElement('span');
    no.className = 'slot-no';
    no.textContent = String(i + 1);
    hd.appendChild(no);
    if (s) {
      var hero = heroOf(s.hero);
      if (hero) {
        var img = document.createElement('img');
        img.src = DATA.portraits[hero.slug] || '';
        img.alt = hero.zh;
        hd.appendChild(img);
        var hn = document.createElement('span');
        hn.className = 'slot-hn';
        hn.textContent = hero.zh;
        hd.appendChild(hn);
        var mtag = document.createElement('span');
        mtag.className = 'slot-mt';
        mtag.textContent = LANGNAME[s.lang] + ' · ' + LVL[s.lvl].replace('Lv.', 'Lv.');
        hd.appendChild(mtag);
      }
    }
    d.appendChild(hd);

    var tx = document.createElement('div');
    tx.className = 'slot-tx' + (s ? '' : ' ph');
    tx.textContent = s ? s.text : '点这里选中这一格，再点「生成」';
    d.appendChild(tx);

    if (s && s.gloss) {
      var g = document.createElement('div');
      g.className = 'slot-g';
      g.textContent = '中：' + s.gloss;
      d.appendChild(g);
    }

    if (s) {
      var btns = document.createElement('div');
      btns.className = 'slot-btns';
      var cp = document.createElement('button');
      cp.type = 'button';
      cp.textContent = '复制';
      cp.addEventListener('click', function (ev) { ev.stopPropagation(); copySlot(i); });
      var cl = document.createElement('button');
      cl.type = 'button';
      cl.className = 'clr';
      cl.textContent = '清空';
      cl.addEventListener('click', function (ev) {
        ev.stopPropagation();
        slots[i] = null;
        renderSlots();
      });
      btns.appendChild(cp);
      btns.appendChild(cl);
      d.appendChild(btns);
    }

    d.addEventListener('click', function () { setActive(i); });
    box.appendChild(d);
  });
  $('btnGen').textContent = '生成到第 ' + (active + 1) + ' 格';
}

function copySlot(i) {
  var s = slots[i];
  if (!s) return;
  var txt = s.text + (s.gloss ? '\n（' + s.gloss + '）' : '');
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(txt).then(function () { toast('已复制第 ' + (i + 1) + ' 格'); },
      function () { fallbackCopy(txt); });
  } else { fallbackCopy(txt); }
}

function gen() {
  if (!curHero) { toast('先点一个英雄'); return; }
  // retry a few times so the four slots do not repeat the same sentence
  var usedText = {};
  slots.forEach(function (s, i) { if (s && i !== active) usedText[s.text] = 1; });
  var line = buildLine();
  for (var t = 0; t < 20 && usedText[line.text]; t++) line = buildLine();
  slots[active] = line;                    // the slot keeps this context
  var next = -1;
  for (var k = 1; k <= slots.length; k++) {
    var idx = (active + k) % slots.length;
    if (!slots[idx]) { next = idx; break; }
  }
  if (next >= 0) setActive(next); else renderSlots();
}

/* clicking a slot restores that teammate's hero / behaviour / language / level */
function setActive(i) {
  active = i;
  var s = slots[i];
  if (s) {
    curHero = s.hero;
    $('selLang').value = s.lang;
    $('selLvl').value = String(s.lvl);
    renderHeroGrid();
    fillBehaviors();
    if (s.behKey) $('selBeh').value = s.behKey;
  }
  renderSlots();
}

function toast(msg) {
  var t = $('toast');
  t.textContent = msg;
  t.classList.add('show');
  if (toast._t) clearTimeout(toast._t);
  toast._t = setTimeout(function () { t.classList.remove('show'); }, 1500);
}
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

function renderList() {
  var list = $('impList'), cnt = $('impCnt');
  list.innerHTML = '';
  if (!custom.length) { list.className = 'list'; cnt.textContent = '暂无自定义文本。'; return; }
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
      var arr = Array.isArray(j) ? j : (j && Array.isArray(j.lines) ? j.lines : null);
      if (arr) return arr.map(function (x) {
        if (x && typeof x === 'object') return (x.t || x.text || '') + (x.g ? ' ## ' + x.g : '');
        return String(x);
      });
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

$('btnGen').addEventListener('click', gen);
$('btnRnd').addEventListener('click', function () {
  var h = pick(DATA.heroes);
  selectHero(h.en);
  $('selLang').value = pick(['zh','en','kr','ja']);
  $('selLvl').value = String(Math.floor(Math.random() * 5));
  fillBehaviors();
  var opts = $('selBeh').options;
  if (opts.length) $('selBeh').selectedIndex = Math.floor(Math.random() * opts.length);
  gen();
});
$('btnClearAll').addEventListener('click', function () {
  slots = [null, null, null, null];
  active = 0;
  renderSlots();
  toast('已清空四格');
});
$('selLang').addEventListener('change', function () { fillBehaviors(); });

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
  saveCustom(); renderList(); toast('已清空');
});

loadCustom();
curHero = 'Winston';
renderHeroGrid();
fillBehaviors();
renderSlots();
renderList();
</script>
</body>
</html>
"""

OUTFILE.write_text(HTML.replace("__DATA__", data_js), encoding="utf-8")
print("wrote:", OUTFILE)
print("size :", OUTFILE.stat().st_size, "bytes")
print("heroes:", len(HEROES), rc)
print("portraits:", len(portraits))
print("generic behaviours:", sum(len(c["list"]) for c in BEHAVIORS))
print("hero-specific behaviours:", sum(len(v) for v in HERO_BEHAVIORS.values()))
print("templates:", {k: [len(r) for r in v] for k, v in TEMPLATES.items()})
print("total template lines:", sum(len(r) for v in TEMPLATES.values() for r in v))
print("languages:", LANGS)
print("profanity guard: PASS (0 hits)")
