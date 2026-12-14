# -*- coding: utf-8 -*-
"""Per-hero high-frequency behaviours, ordered by how often they get complained about.

Each entry: (中文, English, 한국어, 日本語)
Written from the real ability names (see the ability table pulled from
wiki.counterpick.app). Kept as noun phrases so they slot into {B} safely.

NOTE: English uses gerund/noun form, Korean avoids variable particles,
Japanese must stay a noun phrase - the same rules as the generic behaviours.
"""

HERO_BEHAVIORS = {
    # ---------------- 重装 tank ----------------
    "Orisa": [
        ("强固防御白开", "never popping Fortify", "강화 방어 안 씀", "フォーティファイ未使用"),
        ("标枪打空", "whiffing the javelin", "에너지 창 빗나감", "ジャベリン空振り"),
        ("标枪旋击不挡弹", "never blocking with Javelin Spin", "창 회전 안 씀", "ジャベリン・スピン未使用"),
        ("大招空转", "ulting into nothing", "궁극기 허공에 씀", "アルティメット空振り"),
    ],
    "Zarya": [
        ("粒子屏障只顾自己", "bubbling only herself", "자기 방벽만 씀", "自分のバリアだけ"),
        ("重力喷涌空放", "missing Graviton Surge", "중력자탄 헛방", "グラビトンサージ空振り"),
        ("能量不涨就打", "fighting at zero charge", "에너지 0으로 싸움", "エネルギー0で開戦"),
        ("投射屏障乱交", "bubbling at random", "투사 방벽 아무 데나", "バリアを適当に配る"),
    ],
    "Hazard": [
        ("尖刺墙挡队友", "walling off their own team", "가시벽으로 팀을 막음", "スパイクウォールで味方を遮る"),
        ("狂跃冲进人堆", "leaping into the enemy team", "도약으로 적진에 들어감", "跳躍で敵陣に突っ込む"),
        ("千针雨空放", "whiffing Downpour", "천침우 헛방", "ダウンプア空振り"),
        ("尖刺护体不用", "never using Spike Guard", "가시 방어 안 씀", "スパイクガード未使用"),
    ],
    "Domina": [
        ("屏障阵列不挡", "never putting up the barrier", "방벽 배열 안 씀", "バリアアレイ未使用"),
        ("爆能水晶不引爆", "never detonating the crystal", "폭발 수정 안 터뜨림", "クリスタルを起爆しない"),
        ("全景牢笼空放", "missing Panopticon", "전경 감옥 헛방", "パノプティコン空振り"),
        ("音速斥力场乱推", "repulsing at nothing", "음속 척력 아무 데나", "斥力フィールドを無駄撃ち"),
    ],
    "Ramattra": [
        ("虚空屏障不放", "never using Void Barrier", "공허 방벽 안 씀", "ヴォイドバリア未使用"),
        ("天罚形态不开", "never going Nemesis", "천벌 형태 안 씀", "ネメシス形態に行かない"),
        ("诛开在空地上", "ulting in the open", "주를 허공에 씀", "アナイアレーションを空振り"),
        ("吞噬漩涡空放", "missing Ravenous Vortex", "탐식 소용돌이 헛방", "ヴォルテックス空振り"),
    ],
    "Reinhardt": [
        ("盾举着不推进", "holding shield without pushing", "방벽만 들고 안 나감", "シールドを構えたまま進まない"),
        ("冲锋送人头", "charging into the enemy team", "돌진으로 적진에", "チャージで敵陣へ突っ込む"),
        ("裂地猛击空放", "missing Earthshatter", "대지 분쇄 헛방", "アースシャター空振り"),
        ("烈焰打击不放", "never using Fire Strike", "화염 타격 안 씀", "ファイアストライク未使用"),
    ],
    "Roadhog": [
        ("链钩钩坦克", "hooking tanks", "탱크를 갈고리로", "タンクをフックする"),
        ("链钩空放", "whiffing the hook", "갈고리 빗나감", "フック空振り"),
        ("满血还要呼吸", "using Take a Breather at full HP", "풀피에 호흡기 씀", "満タンでブリーザー"),
        ("鸡飞狗跳把人推走", "knocking enemies away with Whole Hog", "돼지 몰이로 적을 밀어냄", "ホールホッグで押し返す"),
    ],
    "Mauga": [
        ("心脏过载不开", "never using Cardiac Overdrive", "심장 과부하 안 씀", "カーディアックオーバードライブ未使用"),
        ("笼中斗把自己人关进去", "caging their own team", "아군까지 가둠", "味方ごとケージファイト"),
        ("蛮力冲撞冲进人堆", "charging into the whole team", "돌진으로 적진에 들어감", "オーバーランで敵陣に"),
        ("整局只打坦克", "shooting the tank all game", "탱크만 씀", "タンクだけ撃つ"),
    ],
    "Doomfist": [
        ("火箭重拳打空", "whiffing Rocket Punch", "로켓 주먹 빗나감", "ロケットパンチ空振り"),
        ("裂地重拳跳进人堆", "slamming into the middle of them", "지진 강타로 적진에", "スラムで敵陣に飛び込む"),
        ("悍猛格挡不开", "never using Power Block", "강력 방어 안 씀", "パワーブロック未使用"),
        ("毁天灭地空放", "missing Meteor Strike", "메테오 스트라이크 헛방", "メテオストライク空振り"),
    ],
    "Wrecking Ball": [
        ("撞墙掉血", "rolling into walls and feeding", "벽에 박고 피가 빠짐", "壁にぶつかって体力を削る"),
        ("感应护盾不开", "never popping Adaptive Shield", "적응 보호막 안 씀", "アダプティブシールド未使用"),
        ("重力坠击空放", "missing the slam", "중력 낙하 헛방", "パイルドライバー空振り"),
        ("地雷禁区空放", "minefield on empty ground", "지뢰밭 허공에 씀", "地雷原を空振り"),
    ],
    "Winston": [
        ("跳进去没队友", "jumping in alone", "혼자 뛰어듦", "単独でジャンプ"),
        ("只跳坦克", "jumping the tank", "탱크만 쫓음", "タンクだけ追う"),
        ("屏障发射器不放", "never dropping the barrier", "방벽 발사기 안 씀", "バリア投射器未使用"),
        ("原始暴怒开空", "wasting Primal Rage", "본능의 분노 허공", "プライマルレイジ空振り"),
    ],
    "Sigma": [
        ("实验屏障不架", "never putting up the barrier", "실험 방벽 안 씀", "実験バリア未使用"),
        ("动能俘获不用", "never using Kinetic Grasp", "운동 흡수 안 씀", "キネティックグラスプ未使用"),
        ("引力乱流空放", "missing Gravitic Flux", "중력 유동 헛방", "グラビティックフラックス空振り"),
        ("质量吸附砸空气", "dropping the boulder on nothing", "질량 흡착 헛방", "ロックを空振り"),
    ],
    "Junker Queen": [
        ("命令怒吼不开", "never using Commanding Shout", "명령 포효 안 씀", "コマンドシャウト未使用"),
        ("轰翻天空放", "missing Rampage", "광란의 질주 헛방", "ランページ空振り"),
        ("血斩不续航", "never landing Carnage", "출혈 참격 못 맞춤", "カーネイジを当てられない"),
        ("冲最前面送", "frontlining into death", "앞에 서서 죽음", "最前線で死ぬ"),
    ],
    "D.Mon": [
        ("机甲碎了不呼叫", "never calling the mech", "메카를 안 부름", "メックを呼ばない"),
        ("突进刺击空放", "whiffing the lunge", "돌진 찌르기 빗나감", "突進突きを空振り"),
        ("强力屏障不挡", "never blocking with the barrier", "강력 방벽 안 씀", "強力バリア未使用"),
        ("无极斩空放", "wasting the ult", "극한 베기 허공", "アルティメット空振り"),
    ],
    "D.Va": [
        ("防御矩阵不开", "never using Defense Matrix", "방어 기재 안 씀", "ディフェンスマトリックス未使用"),
        ("自毁空爆", "wasting Self-Destruct", "자폭 헛방", "自爆空振り"),
        ("飞进人堆送", "flying into the middle of them", "적진에 날아감", "敵陣に飛び込む"),
        ("机甲碎了不换", "not calling the mech", "메카를 안 부름", "メックを呼ばない"),
    ],

    # ---------------- 输出 dps ----------------
    "Emre": [
        ("赛博手雷乱扔", "wasting Cybergrenade", "사이버 수류탄 헛방", "サイバーグレネード空振り"),
        ("覆盖协议不开", "never using Cover Protocol", "커버 프로토콜 안 씀", "カバープロトコル未使用"),
        ("机变体征不用", "ignoring Adaptive Form", "기변 체징 안 씀", "アダプティブフォーム未使用"),
        ("站最前面挨打", "standing on the front line", "최전선에 서 있음", "最前線に立ってる"),
    ],
    "Ashe": [
        ("延时雷管空爆", "whiffing Dynamite", "지연 뇌관 헛방", "ダイナマイト空振り"),
        ("鲍勃放空", "Bob on nothing", "밥을 허공에 부름", "ボブを空振り"),
        ("被贴脸不换位置", "not repositioning when dived", "붙으면 자리 안 옮김", "詰められても移動しない"),
        ("短筒猎枪不用", "never using the Coach Gun", "산탄총 안 씀", "コーチガン未使用"),
    ],
    "Anran": [
        ("朱羽焚空放", "missing the Zhu Yu ult", "주우분 헛방", "朱羽焚のウルト空振り"),
        ("煽火风乱扔", "wasting Blaze Wind", "선화풍 헛방", "煽火風を空振り"),
        ("燃到一半跑", "running away mid-burn", "데우다 도망감", "燃やしながら逃げる"),
        ("不带闪就进", "diving without the dash", "돌진 없이 들어감", "ダッシュせず突っ込む"),
    ],
    "Hanzo": [
        ("竜箭空放", "whiffing Dragonstrike", "용의 분노 헛방", "竜撃剣空振り"),
        ("音箭不放", "never using Sonic Arrow", "음파 화살 안 씀", "ソニックアロー未使用"),
        ("站最前面射", "standing in the very front", "맨 앞에 서 있음", "最前線にいる"),
        ("箭全部打空", "missing every arrow", "화살이 다 빗나감", "矢が全部外れる"),
    ],
    "Bastion": [
        ("强攻模式不换位置", "never repositioning in Assault", "돌격 모드로 안 옮김", "アサルトモードで動かない"),
        ("火炮模式空放", "missing Artillery", "포격 모드 헛방", "砲撃モード空振り"),
        ("战术榴弹不打", "never using the grenade", "전술 유탄 안 씀", "A-36グレネード未使用"),
        ("被切不换模式", "not swapping form under pressure", "압박받아도 안 바꿈", "粘られても切り替えない"),
    ],
    "Pharah": [
        ("火箭弹幕空放", "whiffing Barrage", "로켓 탄막 헛방", "バラージ空振り"),
        ("飞在开阔地上空", "flying in the open", "허공에 떠 있음", "上空で無防備"),
        ("震荡冲击乱用", "wasting Concussive Blast", "충격파 헛방", "コンカッシブブラスト空振り"),
        ("燃料用完掉下来", "falling with no fuel", "연료 없이 추락", "燃料切れで落下"),
    ],
    "Freja": [
        ("瞄准射击打空", "missing the charged shot", "조준 사격 빗나감", "狙撃が外れる"),
        ("上升气流不用", "never using Updraft", "상승 기류 안 씀", "アップドラフト未使用"),
        ("流星索不绑", "never using Bolas", "볼라 안 씀", "ボーラ未使用"),
        ("一直站地面", "staying on the ground", "땅에 붙어 있음", "地上に残り続ける"),
    ],
    "Hudson": [
        ("站桩输出", "standing still while shooting", "서서 쏘기만 함", "立ち撃ちばかり"),
        ("大招空放", "whiffing the ult", "궁극기 헛방", "アルティメット空振り"),
        ("被切不换", "not swapping under pressure", "압박받아도 안 바꿈", "粘られても変えない"),
        ("整局只打坦克", "shooting the tank all game", "탱크만 씀", "タンクだけ撃つ"),
    ],
    "Widowmaker": [
        ("一枪都没中", "missing every shot", "한 발도 못 맞춤", "一発も当たらない"),
        ("抓钩送进人堆", "hooking into a lost fight", "갈고리로 죽는 자리", "フックで死にに行く"),
        ("一直站同一条线", "sitting on the same sightline", "같은 라인에 계속", "同じラインに居座る"),
        ("剧毒诡雷不放", "never using Venom Mine", "독 지뢰 안 씀", "ヴェノムマイン未使用"),
    ],
    "Echo": [
        ("人格复制复个坦克", "copying the tank", "탱크를 복제", "タンクをコピー"),
        ("聚焦光线空放", "missing Focus Beam", "집중 광선 헛방", "フォーカスビーム空振り"),
        ("飞到狙击线上", "flying into sniper range", "저격 범위에서 날음", "スナイパーの射線に飛ぶ"),
        ("黏性炸弹打空", "whiffing Sticky Bombs", "점착 폭탄 빗나감", "スティッキーボム空振り"),
    ],
    "Cassidy": [
        ("神射手空放", "whiffing Deadeye", "신射手 헛방", "デッドアイ空振り"),
        ("闪光弹不交", "never using Flashbang", "플래시뱅 안 씀", "フラッシュバン未使用"),
        ("翻滚不用", "never rolling", "구르기 안 씀", "コンバットロール未使用"),
        ("站最前面", "playing on the front line", "최전선에서 플레이", "最前線でプレイ"),
    ],
    "Junkrat": [
        ("炸弹轮胎空放", "whiffing RIP-Tire", "타이어 헛방", "RIPタイヤ空振り"),
        ("捕兽夹不埋", "never placing the trap", "덫을 안 놓음", "トラップ未設置"),
        ("地雷炸自己", "blowing himself up", "자기 지뢰에 맞음", "自分の地雷で吹き飛ぶ"),
        ("榴弹打空气", "grenades into nothing", "유탄을 허공에", "榴弾を空振り"),
    ],
    "Tracer": [
        ("脉冲炸弹空放", "whiffing the Pulse Bomb", "펄스 폭탄 헛방", "パルスボム空振り"),
        ("闪回用太早", "recalling too early", "회귀가 너무 일찍", "リコールが早すぎる"),
        ("闪进人堆送", "blinking into the enemy team", "적진에 블링크", "敵陣にブリンク"),
        ("一直打坦克", "farming the tank", "탱크만 때림", "タンクだけ撃つ"),
    ],
    "Mei": [
        ("冰墙挡队友", "walling off their own team", "얼음벽으로 팀을 막음", "アイスウォールで味方を遮る"),
        ("暴雪空放", "whiffing Blizzard", "눈보라 헛방", "ブリザード空振り"),
        ("急冻乱交", "spamming Cryo-Freeze", "빙결을 남발", "クリオフリーズを乱用"),
        ("一个人都冻不住", "never freezing anyone", "아무도 못 얼림", "誰も凍らせられない"),
    ],
    "Soldier: 76": [
        ("战术目镜空放", "whiffing Tactical Visor", "전술 바이저 헛방", "タクティカルバイザー空振り"),
        ("生物力场不开", "never dropping Biotic Field", "생체 역장 안 씀", "バイオティックフィールド未使用"),
        ("站着不动开枪", "standing still while shooting", "서서 쏘기만 함", "立ち撃ちばかり"),
        ("螺旋飞弹打空", "whiffing Helix Rockets", "헬릭스 헛방", "ヘリックスロケット空振り"),
    ],
    "Reaper": [
        ("死亡绽放空放", "whiffing Death Blossom", "죽음의 꽃 헛방", "デスブロッサム空振り"),
        ("满血就开幽灵", "wraithing out at full HP", "풀피에 유령화", "満タンでレイスフォーム"),
        ("暗影步送进人堆", "shadow-stepping into the enemy team", "그림자 걸음으로 적진에", "シャドウステップで敵陣へ"),
        ("贴脸打坦克", "hugging the tank", "탱크에 붙음", "タンクに張り付く"),
    ],
    "Shion": [
        ("杀戮狂宴空放", "whiffing the ult", "광연 헛방", "アルティメット空振り"),
        ("机动闪避不用", "never dodging", "회피 안 씀", "回避未使用"),
        ("交叉枪决打空", "whiffing Crossfire", "교차 사격 빗나감", "クロスファイア空振り"),
        ("冲得太靠前", "diving too deep", "너무 깊이 들어감", "深追いしすぎる"),
    ],
    "Sojourn": [
        ("机体超频空放", "whiffing Overclock", "오버클록 헛방", "オーバークロック空振り"),
        ("机动滑铲不用", "never sliding", "슬라이딩 안 씀", "パワースライド未使用"),
        ("干扰弹乱扔", "wasting Disruptor Shot", "교란탄 헛방", "ディスラプターショット空振り"),
        ("电磁炮不开", "never firing the railgun", "레일건 안 씀", "レールガン未使用"),
    ],
    "Venture": [
        ("钻地逃跑用太早", "burrowing out too early", "너무 일찍 땅굴", "早すぎるバロー"),
        ("钻头突刺空放", "whiffing the drill dash", "드릴 돌진 빗나감", "ドリルダッシュ空振り"),
        ("地壳震击空放", "whiffing Tectonic Shock", "지각 충격 헛방", "テクトニックショック空振り"),
        ("钻进人堆送", "burrowing into the enemy team", "적진에 땅굴", "敵陣に潜り込む"),
    ],
    "Torbjörn": [
        ("炮台放出生点", "turret at spawn", "포탑을 스폰에", "タレットをスポーンに"),
        ("熔火核心空放", "whiffing Molten Core", "용융 핵 헛방", "モルテンコア空振り"),
        ("热力过载不开", "never using Overload", "열기 과부하 안 씀", "オーバーロード未使用"),
        ("炮台被秒拆", "turret dies instantly", "포탑이 금방 부서짐", "タレットがすぐ壊れる"),
    ],
    "Sierra": [
        ("锚点无人机不放", "never placing the anchor drone", "앵커 드론 안 씀", "アンカードローン未使用"),
        ("震地手雷空放", "whiffing the shock grenade", "지진 수류탄 헛방", "ショックグレネード空振り"),
        ("开路先锋空放", "whiffing the ult", "선봉대 헛방", "アルティメット空振り"),
        ("追踪弹乱丢", "wasting Homing Bolts", "추적탄 헛방", "ホーミングボルト空振り"),
    ],
    "Genji": [
        ("开斩不收人", "blading into nothing", "용검으로 아무것도 못 함", "龍撃剣で何も取れない"),
        ("影进人堆送", "dashing into the enemy team", "그림자로 적진에", "影で敵陣に突っ込む"),
        ("闪用太早", "deflecting too early", "반사가 너무 일찍", "弾きが早すぎる"),
        ("对着坦克砍", "swinging at the tank", "탱크를 침", "タンクを斬る"),
    ],
    "Vendetta": [
        ("招架姿态不开", "never parrying", "패링 안 씀", "パリィ未使用"),
        ("斩地巨剑空放", "whiffing the ult", "지면 베기 헛방", "アルティメット空振り"),
        ("飞空斩击空放", "whiffing the air slash", "공중 베기 헛방", "空中斬撃空振り"),
        ("旋风疾步冲进人堆", "whirling into the enemy team", "선풍 돌진으로 적진에", "旋風ステップで敵陣へ"),
    ],
    "Symmetra": [
        ("传送面板放错地方", "teleporter in a useless spot", "텔레포트 위치가 이상함", "テレポーターが無意味"),
        ("哨戒炮不放", "never placing turrets", "포탑 안 놓음", "タレット未設置"),
        ("光子屏障不挡", "never using Photon Barrier", "광자 방벽 안 씀", "フォトンバリア未使用"),
        ("一直打坦克", "farming the tank", "탱크만 때림", "タンクだけ撃つ"),
    ],

    # ---------------- 支援 support ----------------
    "Ana": [
        ("麻醉镖空放", "whiffing Sleep Dart", "수면총 빗나감", "スリープダーツ空振り"),
        ("纳米给错人", "Nano on the wrong target", "나노를 엉뚱한 곳에", "ナノを違う相手に"),
        ("生物手雷乱扔", "wasting Biotic Grenade", "생체 수류탄 헛방", "バイオティックグレネード空振り"),
        ("不奶坦克", "never healing the tank", "탱크를 안 챙김", "タンクを癒やさない"),
    ],
    "Baptiste": [
        ("维生力场不开", "never using Immortality Field", "생명력 장 안 씀", "イモータリティフィールド未使用"),
        ("增幅矩阵空放", "whiffing Amplification Matrix", "증폭 행렬 헛방", "アンプリフィケーションマトリックス空振り"),
        ("愈合冲击不用", "never using Regenerative Burst", "재생 충격 안 씀", "リジェネレイティブバースト未使用"),
        ("躲在坦克后面", "hiding behind the tank", "탱크 뒤에 숨음", "タンクの後ろに隠れる"),
    ],
    "Brigitte": [
        ("盾击空放", "whiffing Shield Bash", "방패 강타 헛방", "シールドバッシュ空振り"),
        ("恢复包不丢", "never throwing Repair Packs", "회복 팩 안 던짐", "リペアパック未使用"),
        ("集结号令不开", "never using Rally", "집결령 안 씀", "ラリー未使用"),
        ("冲最前面送", "frontlining into death", "최전선에서 죽음", "最前線で死ぬ"),
    ],
    "Zenyatta": [
        ("乱不挂对面", "never putting Discord on anyone", "부조화 구슬 안 씀", "不和の玉未使用"),
        ("谐不挂坦克", "never orbing the tank", "조화 구슬 안 씀", "調和の玉未使用"),
        ("圣开太早", "transcending too early", "초월이 너무 일찍", "超越が早すぎる"),
        ("站最前面", "standing in front", "앞에 서 있음", "最前線に立つ"),
    ],
    "Jetpack Cat": [
        ("救生索不拉", "never pulling Lifeline", "생명줄 안 씀", "ライフライン未使用"),
        ("猫猫劫空放", "whiffing the ult", "고양이 난동 헛방", "アルティメット空振り"),
        ("咻咻飞送进人堆", "flying into the enemy team", "적진으로 날아감", "敵陣に飛んでいく"),
        ("一个人飞走", "flying off alone", "혼자 날아다님", "単独で飛び回る"),
    ],
    "Sombra": [
        ("电磁脉冲空放", "EMP into nothing", "EMP 헛방", "EMP空振り"),
        ("不黑关键的人", "hacking nobody important", "중요한 대상 안 해킹", "重要な相手をハックしない"),
        ("传送器放死角", "translocator in a bad spot", "위치 전송을 이상한 곳에", "トランスロケーターが死角"),
        ("黑完就跑", "hacking then hiding", "해킹하고 숨음", "ハックして隠れる"),
    ],
    "Lúcio": [
        ("音障不交", "never using Sound Barrier", "강음 안 씀", "サウンドバリア未使用"),
        ("全程挂治疗", "staying on healing the whole time", "계속 힐 모드", "ずっとヒールでいる"),
        ("音波空放", "whiffing Soundwave", "음파 헛방", "サウンドウェーブ空振り"),
        ("滑墙送进人堆", "wall-riding into the enemy team", "벽 타고 적진에", "壁走りで敵陣へ"),
    ],
    "Moira": [
        ("生化之球只打伤害", "orbing damage only", "피해 구슬만 던짐", "ダメージ球ばかり"),
        ("满血就消散", "fading out at full HP", "풀피에 소멸", "満タンでフェードアウト"),
        ("聚合射线空放", "whiffing Coalescence", "융합 광선 헛방", "コアレッセンス空振り"),
        ("追着对面奶打", "chasing the enemy support", "적 서포터만 쫓음", "敵サポートを追う"),
    ],
    "Mizuki": [
        ("缚魂锁链空放", "whiffing the chain", "사슬 헛방", "チェーン空振り"),
        ("替魂纸人不用", "never using the paper doll", "인형 안 씀", "紙人形未使用"),
        ("护魂结界不开", "never using the barrier", "결계 안 씀", "結界未使用"),
        ("安魂灵气空放", "whiffing the ult", "안혼기 헛방", "アルティメット空振り"),
    ],
    "Lifeweaver": [
        ("生命之握拉错人", "pulling the wrong teammate", "엉뚱한 아군을 당김", "違う味方を引っ張る"),
        ("花瓣平台放错地方", "petal platform in a bad spot", "꽃잎 발판이 이상한 곳", "ペタルプラットフォームが無意味"),
        ("生命之树空放", "tree on nothing", "나무를 허공에", "ツリーを空振り"),
        ("只奶坦克", "healing only the tank", "탱크만 힐", "タンクだけ回復"),
    ],
    "Mercy": [
        ("整局只牵一个人", "pocketing one teammate all game", "한 명에만 붙어 있음", "一人にずっと張り付く"),
        ("复活送进人堆", "rezzing into the enemy team", "적진에서 부활", "敵陣でリザレクション"),
        ("守护天使不用", "never using Guardian Angel", "수호 천사 안 씀", "ガーディアンエンジェル未使用"),
        ("站最前面", "standing in front", "앞에 서 있음", "最前線に立つ"),
    ],
    "Wuyang": [
        ("养神泉不放", "never placing the spring", "양신천 안 놓음", "養神の泉未設置"),
        ("惊涛破空放", "whiffing the ult", "경도파 헛방", "アルティメット空振り"),
        ("翻江浪空放", "whiffing the wave", "번강랑 헛방", "ハイウェーブ空振り"),
        ("离队友太远", "standing too far back", "너무 뒤에 있음", "前に出てこない"),
    ],
    "Kiriko": [
        ("铃交太早", "using Suzu too early", "방울이 너무 일찍", "鈴が早すぎる"),
        ("瞬送进人堆", "teleporting into the enemy team", "텔레포트로 적진에", "テレポートで敵陣へ"),
        ("狐空放", "whiffing Kitsune Rush", "여우 신력 헛방", "狐の加護空振り"),
        ("只奶坦克", "healing only the tank", "탱크만 힐", "タンクだけ回復"),
    ],
    "Doctrine": [
        ("焕生无人机不挂", "never using the drone", "드론 안 씀", "ドローン未使用"),
        ("救赎恩典空放", "whiffing Redemption", "구원의 은총 헛방", "アルティメット空振り"),
        ("灌注给错人", "infusing the wrong target", "잘못된 대상에게 관주", "違う相手に注入"),
        ("一直在打输出", "damage only", "딜만 함", "攻撃ばかり"),
    ],
    "Illari": [
        ("治疗光塔放出生点", "pylon at spawn", "치료 탑을 스폰에", "ピロンをスポーンに"),
        ("桎梏灼日空放", "whiffing Captive Sun", "포박 태양 헛방", "キャプティブサン空振り"),
        ("烈日冲击空放", "whiffing Outburst", "열일 충격 헛방", "アウトバースト空振り"),
        ("光塔被秒拆", "pylon dies instantly", "탑이 금방 부서짐", "ピロンがすぐ壊れる"),
    ],
    "Juno": [
        ("轨道射线空放", "whiffing Orbital Ray", "궤도 광선 헛방", "オービタルレイ空振り"),
        ("超能环域放错地方", "ring in a bad spot", "환영이 이상한 곳", "ハイパーリングが無意味"),
        ("滑翔推进不用", "never using Glide Boost", "활공 추진 안 씀", "グライドブースト未使用"),
        ("飞得太高挨打", "flying too high", "너무 높이 날음", "高く飛びすぎる"),
    ],
}
