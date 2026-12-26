# GENERATED FROM engine_ui
# source: engine_ui/templates/script.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:06Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 极简演示入口（非剧情正文）
#  ------------------------------------------------------------
#  · 仅用于引擎 / 皮肤自检：一段对白 + 一处选项；
#  · 剧情正文由各作品工程在接入期替换本文件；
# ============================================================

init python:
    import os
    config.keymap["self_voicing"] = []



default persistent.vn6_window_migrated_v4 = False

# Alpha 自检分支标记：greet（先按上下级礼数）/ old（先问旧识旧事）
default flag_opening = ""


label before_main_menu:
    return


label splashscreen:

    $ preferences.self_voicing = False
    # 契约禁令：首启不强制写 preferences.physical_size；画布档位由适配层 init 期一次性绑定，
    # 窗口尺寸交给玩家 / 引擎，不在此处回写。窗口化偏好保留默认（非全屏）。
    if not persistent.vn6_window_migrated_v4:
        $ preferences.fullscreen = False
        $ persistent.vn6_window_migrated_v4 = True

    if not preferences.text_cps or preferences.text_cps > 80:
        $ preferences.text_cps = 28

    # S1 制作方白卡 → S2 引擎白卡 → S3 加载屏（时长沿用母版启动序列口径）
    show screen prod_card
    with None
    $ renpy.pause(0.5, hard=True)
    hide screen prod_card

    show screen fv_splash
    with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    hide screen fv_splash

    call fv_preload_run


    return




# ---------- VN6《旧识》1.28.1-beta 自检开场 ----------
#  仅使用已入库背景（vn6_004 开放工位区）与已入库立绘（zhouweian 周维安）；
#  一段重逢开场 + 一处二选一，两条分支各有实际结果，汇合后收束到自检尾注。



label start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ fv_unlock_chapter("ch01")
    $ fv_stage_reset()

    # 正文入口：进入第一章。原 Alpha 开场二选一探针完整保留于 vn6_legacy_start（未删除，备查）。
    jump vn6_ch01


label vn6_legacy_start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ fv_unlock_chapter("ch01")

    scene bg vn6_004 with Dissolve(0.6)
    play music "audio/bgm/oga_BGM_Gamma.mp3" loop fadein 1.5 fadeout 1.5 volume 0.55

    "入职第一天，工牌在口袋里硌着胸口。我按着楼层指引走到开放工位区，晨间的光隔着落地窗铺在一排一排桌面上。"
    "报到名单上的部门负责人姓周。我没多想，找了靠窗的空位把包放下。"

    $ fv_focus("zhouweian", "serious")
    zhouweian "新入职的？跟我来办公室，先把试用期的日程对一遍。"

    "声音落下来的时候，我抬眼。办公桌后的人扶了扶桌沿，眉眼还是十年前的轮廓，只是神色压得很平。"

    zhouweian "……周屿？"

    menu:
        "先按上下级礼数，递上工牌":
            $ flag_opening = "greet"
            $ fv_focus("zhouweian", "neutral")
            zhouweian "工牌先放这儿。坐下，我们从本周的排班说起。"
            "我把到嘴边的话咽回去，先接住这层上下级的分寸。"
            jump after_opening
        "直接问起十年前不告而别的事":
            $ flag_opening = "old"
            $ fv_focus("zhouweian", "surprised")
            zhouweian "……这里是办公室。有什么话，下班再说。"
            "他避开视线，语气却没有真的甩开我。"
            jump after_opening

label after_opening:

    if flag_opening == "greet":
        "第一天的对话停在公事上。日头偏过工位，旧识两个字暂时压在了日程表底下。"
    else:
        "一句试探落在办公室的空气里。他没有承认，也没有否认，重逢就这样先开了个头。"

    "（Alpha 自检片段 · 正文待后续迭代续写）"

    return
