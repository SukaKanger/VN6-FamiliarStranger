# ============================================================================
#  VN6《旧识》· 作品配置（本工程唯一允许手写的配置文件）
#  ----------------------------------------------------------------------------
#  本部独立取值：配色 / 作品标识 / 背景钩子 / 计数 / 命名全部属 VN6，
#  不引用其它部工程，也不回链克隆样机目录。样式 / 点位 / 字号 / 圆角 /
#  间距仍由共享框架层冻结，本文件只允许覆盖下列 WORK_* 项。
# ============================================================================

# ---- 作品标识 ----
define WORK_ID = "jiushi"
define WORK_SLUG = "jiushi"
define WORK_TITLE_ZH = "旧识"
define WORK_TITLE_EN = "Familiar Stranger"
# 纯 ASCII 构建名（可执行名 / 发行标识；目录名由 core/50 按 档位 拼合）
# 注意：build.name / build.directory_name 在 init 0 取值，故一并在下方 init -50 提前落 store。
define WORK_BUILD_NAME = "FamiliarStranger"
# Android / 桌面包名，本部独立，与其余六部不重
define WORK_PACKAGE = "com.sukakanger.jiushi"
define WORK_PUBLISHER = "SukaKanger Produced。"

# ---- 结局名册（表项真值；内部 label id 不改，仅对外编号 / 名目映射）----
# 新旧对照：a=vn6_ch28_a→结局一 留任并名；c=vn6_ch28_c→结局二 平移调出；g=vn6_ch28_g→结局三 过渡分部。
# b/d/e/f 为停用底稿（archived_ 前缀死桩），不计入可达结局，禁止复活。
define WORK_ENDING_REGISTRY = [
    {"id": "vn6_ch28_a", "no": "结局一", "title": "留任并名",
     "condition": "非 mediate 且 vn6_rehab（ch06∈archive/photo、ch13∈press/note、ch16≠deny）"},
    {"id": "vn6_ch28_c", "no": "结局二", "title": "平移调出",
     "condition": "非 mediate 且 vn6_rehab 不成立"},
    {"id": "vn6_ch28_g", "no": "结局三", "title": "过渡分部",
     "condition": "ch16 == mediate"},
]

# ---- P0 开局三门槛差异绑定 ----
# 现有取名屏名（回灌通用取名组件到位后切换为新组件屏名）。
define WORK_NAME_SCREEN = "fv_name_entry"
# 开局设置页底部主按钮文案（按本部都市职场气质定制，七部不重复）。
define WORK_START_BUTTON = "刷卡，入职报到"

# ---- Logo（路径参数化；七部各挂各的，不共用一张）----
# 正式标识：旧识 + Familiar Stranger 锁定稿（透明底，主菜单 / 关于页一律用这张）。
define WORK_LOGO_OFFICIAL = "images/branding/logo_hq_vn6.png"
define WORK_LOGO_MASK = "images/branding/logo_hq_vn6.png"
define WORK_LOGO_SRC = "images/branding/logo_hq_vn6.png"
define WORK_LOGO_W = 880
define WORK_LOGO_H = 462
define WORK_LOGO_DW = 533
define WORK_LOGO_DH = 280
define WORK_LOGO_TOP = 56
# 官方 alpha 稿（logo_vn6_alpha.png 880×462）离线实测 alpha 包围盒：crop=(x,y,w,h)=(18,18,844,426)。
# 新统一放大规则按此 bbox 去透明边等比换算；缺省回退整幅画布。
define WORK_LOGO_BBOX = (18, 18, 844, 426)
# 可选：强制 LOGO 中心 x（0.0–1.0）；None 时由核心锚点按当前模式实算。
define WORK_LOGO_CENTER_X = None

# ---- 版本号档位（单一真值在 core/50_ui_version.rpy 拼合，此处只覆盖档位）----
# 注意：core/50 在 init -6 读取 store.WORK_VERSION_*；普通 define 层级太晚，
#       故版本档位与构建名统一在文件末尾的 init -50 块提前赋值。

# ---- 主题配色（11 令牌；键名沿用令牌层约定，取值为 VN6 本部自有配色）----
define WORK_PALETTE = {
    "FV_GOLD":      "#7a2e4a",
    "FV_GOLD_SOFT": "#975C72",
    "FV_GOLD_DIM":  "#552034",
    "FV_INK":       "#2e3440",
    "FV_DIM":       "#7b8592",
    "FV_FAINT":     "#50565F",
    "FV_PANEL":     "#f7f5f0",
    "FV_PANEL_HI":  "#efece5",
    "FV_PAPER":     "#f7f5f0",
    "FV_PAPER_HI":  "#F8F6F2",
    "FV_PAPER_INK": "#2e3440",
}

# ---- 剧情 / 角色钩子（本部六名登场角色；立绘见 work/characters_vn6.rpy）----
define WORK_DEFAULT_PLAYER = "周屿"
define WORK_NAME_PREFIX = ""
define WORK_PROTAG_TAG = "zhouweian"
define WORK_NAME_TO_TAG = {
    "周维安": "zhouweian",
    "许言": "xuyan",
    "林嘉树": "linjiashu",
    "苏航": "suhang",
    "欧阳明远": "ouyangmingyuan",
    "秦朗": "qinlang",
}
define WORK_BUST_CROP = {
    "linjiashu": (550, 55, 408, 408),
    "ouyangmingyuan": (517, 53, 447, 447),
    "qinlang": (408, 39, 574, 574),
    "suhang": (547, 58, 380, 380),
    "xuyan": (660, 58, 380, 380),
    "zhouweian": (456, 45, 517, 517),
}

# ---- 背景钩子（指向本部 images_bg.rpy 已入库的背景标签；cover 适配在框架层）----
define WORK_BG_DAY = "bg vn6_001"
define WORK_BG_NIGHT = "bg vn6_020"
define WORK_BG_MENU_DAY = "bg vn6_001"
define WORK_BG_MENU_NIGHT = "bg vn6_020"
define WORK_BG_LOADING = "bg vn6_002"

# 主菜单背景分层：gradient = 共享场景层渐变带 + 辉光；image = 单张主菜单图；auto 探测。
define WORK_MENU_BG_MODE = "auto"

define WORK_TYPE_SOUND_ENABLED = False
# 逐字打字音绑定（素材全部取自本部既有 audio/ui，不新生成）；留空列表 = 静音。
define WORK_TYPE_TICKS = ["audio/ui/type_3.wav", "audio/ui/type_1.wav", "audio/ui/type_2.wav"]
define WORK_TYPE_TICK_VOLUME = 0.22

# ---- 发行 / 社交外链（七部统一版式；无独立发行页时走 VLink 兜底）----
define WORK_URL_VLINK  = "https://vlink.cc/sukakanger"
define WORK_URL_ITCH   = ""   # 独立发行页；留空则自动用 VLink 兜底
define WORK_URL_GITHUB = "https://github.com/SukaKanger/VN6-FamiliarStranger"
define WORK_URL_BILI   = "https://space.bilibili.com/"
define WORK_URL_AFDIAN = "https://afdian.com/a/sukakanger"
define WORK_URL_DOUYIN = "https://www.douyin.com/"
define WORK_URL_YUEDONG = ""  # 悦动字体：既有工程/配置未检索到精确链接，先挂同风格按钮记为待补

# ---- 计数 / 版本档位 / 构建名：必须在 core init -6 与 init 0 读取前生效，
#       故统一在 init -50 提前落 store（普通 define 层级太晚，读不到）。 ----
init -50 python:
    store.WORK_CHAPTER_TOTAL = 28
    store.WORK_CG_TOTAL      = 31
    store.WORK_ENDING_TOTAL  = 3

    store.WORK_VERSION_MAJOR    = 1
    store.WORK_VERSION_YEAR     = 2026
    store.WORK_VERSION_CHAPTERS = 28
    store.WORK_VERSION_PATCH    = 2
    store.WORK_VERSION_STAGE     = "5-beta"

    store.WORK_BUILD_NAME = "FamiliarStranger"

    # 完整发行名：作品前缀 + 构建名 + 版本段（由 WORK_VERSION_* 拼，不手写版本号）+ 平台后缀。
    # 七部共用同一拼合规则；build.executable_name / 包名取完整名，build.directory_name 取平台中性基名。
    store.WORK_RELEASE_PREFIX = "FluffVN-VN6"
    _rel_tag = "%d.%d.%d-%s" % (
        store.WORK_VERSION_MAJOR,
        store.WORK_VERSION_CHAPTERS,
        store.WORK_VERSION_PATCH,
        store.WORK_VERSION_STAGE,
    )
    store.WORK_RELEASE_BASE = "%s-%s-%s" % (
        store.WORK_RELEASE_PREFIX,
        store.WORK_BUILD_NAME,
        _rel_tag,
    )
    store.WORK_RELEASE_NAME = store.WORK_RELEASE_BASE + "-win"

    # Alpha 自检演示：画廊 28 槽预置解锁供验收；正式版置回 False。
    store.WORK_DEMO_UNLOCK_CG = True

    # 主题令牌提前落 store：core 令牌层 / 模块样式在 init 0 读取，
    # 普通 define 时序偏晚，故与版本档位同一 -50 口径赋值。
    store.WORK_PALETTE = {
        "FV_GOLD":      "#7a2e4a",
        "FV_GOLD_SOFT": "#975C72",
        "FV_GOLD_DIM":  "#552034",
        "FV_INK":       "#2e3440",
        "FV_DIM":       "#7b8592",
        "FV_FAINT":     "#50565F",
        "FV_PANEL":     "#f7f5f0",
        "FV_PANEL_HI":  "#efece5",
        "FV_PAPER":     "#f7f5f0",
        "FV_PAPER_HI":  "#F8F6F2",
        "FV_PAPER_INK": "#2e3440",
    }
    for _tok, _val in store.WORK_PALETTE.items():
        setattr(store, _tok, _val)


# ---- CG 判定台账 + 16:9 焦点表（本轮 28 行复核；基准表 cg_align_20261201）----
# 判定口径：
#   ok     可直接挂：在场 / 物件 / 次序 / 身份与正文锚点吻合，落节拍即可。
#   tweak  微调后挂：仅表层 dressing（光线 / 容器 / 道具措辞 / 站位），
#          单章 ≤5%，不动走向 · 关系 · 伏笔 · 路由；一句旁白对齐后再挂。
#   blocked 冲突锁定：与物种 / 固定物件 / 身份状态 / 在场名录 / 证据链 /
#          阶段次序冲突，或源图缺失；只在画廊锁定态，正文零出场，不许改设定。
init python:

    WORK_CG_JUDGMENT = {
        "cg01": {"status": "tweak", "chapter": "CH1", "anchor": "电梯口初遇 · 雨夜大堂",
                 "note": "图抱纸箱、文件名 7:03；正文为资料 / 帆布包、08:47。道具与时间一句对齐，不动伏笔路由。",
                 "conflict": ""},
        "cg02": {"status": "tweak", "chapter": "CH2", "anchor": "会议空座",
                 "note": "会议室长桌全景：周主位落座翻名册，许言立门旁背包落地，林嘉树靠窗椅边；三人名录与本章吻合，开场场景一句由工位区对齐到小会议室。",
                 "conflict": ""},
        "cg03": {"status": "tweak", "chapter": "CH6", "anchor": "复印机多页",
                 "note": "复印机出纸分拣：许言左、林嘉树右持纸，名录吻合；分拣动作挂在旧照归档节拍，复印件 / 照片去向伏笔不动。",
                 "conflict": ""},
        "cg04": {"status": "tweak", "chapter": "CH7", "anchor": "电梯连问",
                 "note": "电梯口周与许言对视按铃，苏航在会议室席内（对白在屏）不入画；姿态一句对齐，调组流程路由不动。",
                 "conflict": ""},
        "cg05": {"status": "tweak", "chapter": "CH17", "anchor": "辞职信结果",
                 "note": "夜间工位双桌：许言左敲键盘，林嘉树右批注材料，名录吻合；场景由归档室对齐到工位双桌，辞呈未送出的口径不动。",
                 "conflict": ""},
        "cg06": {"status": "tweak", "chapter": "CH10", "anchor": "夜半未发",
                 "note": "夜半并行电话帧：周在电话另一端持机入画，许言桌前持手机；苏航在桌内对白延续，不入此帧。不改谈话走向与申报口径。",
                 "conflict": ""},
        "cg07": {"status": "tweak", "chapter": "CH21", "anchor": "旧工牌",
                 "note": "容器口径：图为抽屉取牌，正文 2014 挂绳收进钱包夹层；一句旁白对齐，不改物件去向。",
                 "conflict": ""},
        "cg08": {"status": "tweak", "chapter": "CH8", "anchor": "组会异议",
                 "note": "组会长桌：周主位端坐主持，许言扶桌起身应异议，林嘉树右侧列席，欧阳 / 秦朗背景省略；站位一句对齐，台账回执节拍不动。",
                 "conflict": ""},
        "cg09": {"status": "tweak", "chapter": "CH3", "anchor": "百叶缝",
                 "note": "百叶缝外周维安停步看临时工位，许言在临时位；林嘉树 / 小赵对白在屏不入画。一句旁观承接，不改接网线节拍。",
                 "conflict": ""},
        "cg10": {"status": "tweak", "chapter": "CH4", "anchor": "空白方案",
                 "note": "犬猫工位对坐空白纸，挂 CH4 初稿返工；正文方案在白板，需一句返工承接；不占 CH3。",
                 "conflict": ""},
        "cg11": {"status": "tweak", "chapter": "CH21", "anchor": "权限改口",
                 "note": "狼犬权限核验；图为闸机刷牌 + 平板，正文答辩室推任命书；场景一句承接，不改路由。",
                 "conflict": ""},
        "cg12": {"status": "tweak", "chapter": "CH23", "anchor": "团建缺席",
                 "note": "狼猫犬年会宴饮；正文宴会厅舞台 / 台下，图为包间圆桌、犬在门口；站位场景一句对齐。欧阳 / 秦朗背景省略；酒杯分级留意。",
                 "conflict": ""},
        "cg13": {"status": "tweak", "chapter": "CH14", "anchor": "硬盘焦痕",
                 "note": "台灯下旧硬盘外壳翻面核验：周左检视、许言右指认；复盘文档 / 撤单函 / U 盘证据链在对白中保留，图面旧盘壳只作物证外观。",
                 "conflict": ""},
        "cg14": {"status": "tweak", "chapter": "CH26", "anchor": "对坐加冰",
                 "note": "夜复盘小会议室：周左、许言右对坐，两杯加冰凉水；苏航 / 钟主席不入此帧。加冰意象一句对齐，复盘口径不动。",
                 "conflict": ""},
        "cg15": {"status": "tweak", "chapter": "CH9", "anchor": "竞品主任",
                 "note": "走廊周与秦朗握手对接，许言抱文件夹在门边，何先生在门内；名录与站位吻合，名片 / 咖啡角伏笔不动。",
                 "conflict": ""},
        "cg16": {"status": "tweak", "chapter": "CH14", "anchor": "会议桌摔本",
                 "note": "会议桌周把名册本册按落桌面，许言持纸、林嘉树右侧入画；情绪以克制认签为底，图面按本动作一句对齐，开放区 / 会议室场景收束到会议室。",
                 "conflict": ""},
        "cg17": {"status": "ok", "chapter": "CH8", "anchor": "空白纸哗然",
                 "note": "狮主位递名单纸、犬对接、狼旁立，三要素吻合；狮眉疤在；林嘉树背景省略。",
                 "conflict": ""},
        "cg18": {"status": "ok", "chapter": "CH10", "anchor": "谈话收尾",
                 "note": "狐(苏航)与犬对坐记录收尾吻合；图夜暖顶光、正文 15:20 下午，光线一句微调不影响落位。",
                 "conflict": ""},
        "cg19": {"status": "tweak", "chapter": "CH16", "anchor": "旧录音",
                 "note": "录音笔前景：周左旁坐、许言右按录音笔；苏航调取、钟主席发问在对白中延续不入画；d 分支同帧为周许小会议室对谈。",
                 "conflict": ""},
        "cg20": {"status": "tweak", "chapter": "CH13", "anchor": "停车场来电",
                 "note": "地库雨夜狼犬吻合；道具图为手机通话，正文续租单复印件拍车门；一句道具动作对齐，续租单伏笔仍在正文。",
                 "conflict": ""},
        "cg21": {"status": "tweak", "chapter": "CH25", "anchor": "归档空抽屉",
                 "note": "归档日清空抽屉：林嘉树左、许言右俯身检视；抽屉内旧物已分摞上桌，空屉只作收纳状态外观，清单 / 归档章节拍不动。",
                 "conflict": ""},
        "cg22": {"status": "tweak", "chapter": "CH18", "anchor": "旧照片",
                 "note": "办公室窗边双人共捏旧合影，周犬两侧持握；此帧在天台对片之前，夜天台凭据回收节拍在正文保留。",
                 "conflict": ""},
        "cg23": {"status": "tweak", "chapter": "CH18", "anchor": "天台烟",
                 "note": "天台凭栏双人帧；烟按分级离屏处理，画面只作持烟轮廓、不点明火不冒烟，正文维持未点燃口径。",
                 "conflict": ""},
        "cg24": {"status": "tweak", "chapter": "CH20", "anchor": "系统提交",
                 "note": "工位双屏提交帧：周在显示器后、许言在键盘前；文档 / 数字核对口径在正文保留，进度条只作系统提交外观。",
                 "conflict": ""},
        "cg25": {"status": "tweak", "chapter": "CH24", "anchor": "交接",
                 "note": "小会议室桌前：许言持平板、林嘉树核清单盖章；何先生 / 秦朗在侧椅不入画。交接以扫描件归档为底，图面平板 / 印章作桌面外观，分支路由不动。",
                 "conflict": ""},
        "cg26": {"status": "tweak", "chapter": "CH19", "anchor": "回访旧楼",
                 "note": "旧楼回访狼犬吻合；图白天刷卡门禁，正文雨夜 20:10 递钥匙 / 新钥匙开门；时间与进门方式一句对齐。",
                 "conflict": ""},
        "cg27": {"status": "tweak", "chapter": "CH27", "anchor": "一行名录",
                 "note": "名录表单前景：周左、许言右握笔；苏航 / 钟主席在会内对白延续不入画。并名口径与三结局路由不动。",
                 "conflict": ""},
        "cg28": {"status": "tweak", "chapter": "CH28", "anchor": "早班电梯",
                 "note": "电梯厅三人：周、许言、林嘉树送行；苏航在桌内办手续不入此帧。按结局路由，a/c/g 三结局可达，名录以在帧三人为准。",
                 "conflict": ""},
    }

    # 16:9 档焦点表；20:9 全画幅不裁，21:9 走 cover 安全裁。
    WORK_CG_FOCUS = {
        "cg01": ("center", "双人左右分置电梯口，居中保狼犬与雨楼"),
        "cg02": ("center", "狼主位居中翻名册，犬左门旁、猫右窗椅边"),
        "cg03": ("center", "犬在复印机左、猫在右持纸，居中保两人与出纸"),
        "cg04": ("center", "电梯门居中，狼左犬右对视按铃"),
        "cg05": ("center", "双桌居中，犬左敲键盘、猫右批注"),
        "cg06": ("center", "狼左犬右各持手机，居中保双人"),
        "cg07": ("center", "工牌前景居中，狼左手与犬俯身两侧入画"),
        "cg08": ("center", "站立异议犬居中，狼猫分坐左右"),
        "cg09": ("center", "百叶居中，狼在缝后、犬在前工位"),
        "cg10": ("center", "空白纸居中，犬猫左右对坐"),
        "cg11": ("center", "闸机居中，犬左刷卡狼右持平板"),
        "cg12": ("center", "猫居中举杯，狼左犬右门口"),
        "cg13": ("center", "旧盘壳前景居中，狼左检视、犬右指认"),
        "cg14": ("center", "加冰水杯居中，狼左犬右对坐"),
        "cg15": ("center", "递接名片居中，狼虎相对"),
        "cg16": ("left",   "摔本主体狼在左半，飞页自左桌散开"),
        "cg17": ("right",  "主位狮在右半，右裁保狮与对接犬"),
        "cg18": ("center", "犬左狐右对坐记录，居中保两人"),
        "cg19": ("center", "录音笔前景居中，狼左犬右"),
        "cg20": ("left",   "狼靠车持物在左半，左裁保狼与车身"),
        "cg21": ("center", "空抽屉前景居中，猫左犬右俯身"),
        "cg22": ("center", "合影居中，狼犬两侧共持"),
        "cg23": ("left",   "点烟主体狼在左半，红点烟线靠左"),
        "cg24": ("center", "显示器居中，狼在后、犬在键盘前"),
        "cg25": ("right",  "盖章动作与印章在右段，右裁保猫与文件"),
        "cg26": ("right",  "刷门禁动作与门禁机在右段，右裁保狼与设备"),
        "cg27": ("center", "申报表居中，狼左犬右握笔"),
        "cg28": ("center", "电梯门居中，狼左、犬中、猫右扶门"),
    }

