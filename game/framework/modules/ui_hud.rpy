# ============================================================
#  VN3 • 对话 HUD 与系统浮层
#  ------------------------------------------------------------
#  对齐 VN2 ui2/10_hud.rpy：自家工具栏承担导航，quick_menu 置空，
#  不再出现 Ren'Py 原生英文皮肤。确认框 / 跳过指示 / 通知全中文。
# ============================================================

init offset = 1

init python:

    # 系统确认框文案映射：把 Ren'Py 内部英文消息翻成中文
    FV_CONFIRM_MAP = {
        "Yes": "确定",
        "No": "取消",
        "Save?": "保存？",
        "Load?": "读取？",
        "Quit?": "退出游戏？",
        "main_menu?": "回到主菜单？",
        # Ren'Py layout 内置长句（00layout.rpy layout.MAIN_MENU / QUIT 等）
        "Are you sure you want to return to the main menu?\nThis will lose unsaved progress.":
            "确定要回到主菜单吗？未保存的进度将会丢失。",
        "Are you sure you want to quit?":
            "确定要退出游戏吗？未保存的进度将会丢失。",
        "Loading will lose unsaved progress.\nAre you sure you want to do this?":
            "读取存档将丢失未保存的进度，确定继续吗？",
        "Are you sure you want to delete this save?":
            "确定要删除这个存档吗？",
        "Are you sure you want to overwrite your save?":
            "确定要覆盖这个存档吗？",
        "Are you sure you want to continue where you left off?":
            "确定要从上次离开处继续吗？",
        "Are you sure you want to end the replay?":
            "确定要结束本次回放吗？",
        "Are you sure you want to begin skipping?":
            "确定要开始快进吗？",
        "Are you sure you want to skip to the next choice?":
            "确定要快进到下一个选项吗？",
        "Are you sure you want to skip unseen dialogue to the next choice?":
            "确定要连未读文本一起快进到下一个选项吗？",
        "Are you sure?": "确定要继续吗？",
    }

    FV_NOTIFY_MAP = {
        "Quick saved": "已快速存档",
        "Quick loaded": "已快速读取",
    }

    # 显示名 → 立绘 tag 兜底映射（fv_speaker 缺失时按名字反查）。
    # 作品差异走 WORK_NAME_TO_TAG；缺省为空，由各部在作品配置里登记。
    FV_NAME_TO_TAG = fv_get("name_to_tag") or {}

    # 胸像裁切表 tag → (x, y, w, h)；作品差异走 WORK_BUST_CROP。
    FV_BUST_CROP = fv_get("bust_crop") or {}

    # 主角立绘 tag（作品配置 WORK_PROTAG_TAG）。
    FV_PROTAG_TAG = fv_get("protag_tag")

    def fv_bust_crop(tag):
        """按 tag 取头肩正方形裁切框；未知 tag 回退居中偏上的通用方窗。"""
        return FV_BUST_CROP.get(tag, (212, 0, 600, 600))

    def fv_avatar_path(tag, expr):
        """按 tag+expr 找立绘；缺差分图回退 neutral；再缺返回 None（占位）。"""
        if not tag:
            return None
        expr = expr or "neutral"
        candidates = [
            "images/chr/%s/%s_%s.png" % (tag, tag, expr),
            "images/chr/%s/%s_neutral.png" % (tag, tag),
        ]
        for p in candidates:
            if renpy.loadable(p):
                return p
        return None

    def fv_resolve_avatar(who):
        """头像与舞台同源：优先说话人名字映射，回退舞台 speaker；返回图片路径或 None。
        旁白 / 无说话人（who 为 None）一律返回 None，走统一占位空槽。"""
        if who is None:
            return None
        tag = FV_NAME_TO_TAG.get(who)
        if not tag:
            tag = store.fv_speaker
        if not tag:
            return None
        expr = store.fv_stage_expr.get(tag, "neutral")
        return fv_avatar_path(tag, expr)

    def fv_say_layout(who, body_size):
        """对白窗自适应几何（竖屏 / 横屏分口径派生，不按 1920 硬编码）。

        横屏：沿用原 1680×270 版式，右侧 242 头像卡贴窗右内缘。
        竖屏：侧卡收起，窗口宽 = safe_w-8、高 300；名字条置顶左端，正文与
        工具栏随窗内宽。字号经 fw_text_scale() 折减并 clamp 到 [22, 30]。
        返回各几何量，供 screen 挂点与 QA 取证复核共用。
        """
        m = fw_metrics()
        cw, ch = m["cw"], m["ch"]
        mx, my = m["margin_x"], m["margin_y"]
        safe_w = m["safe_w"]
        portrait = bool(m["portrait"])
        show_card = who is not None

        if portrait:
            win_w = safe_w - 8.0
            win_h = 300.0
            card_w = card_h = 0.0
            card_x = None
            body_w = win_w - 112.0
            body_y = 64.0
            tool_y = 236.0
            name_top = True
        else:
            win_w = min(1680.0, cw - 2.0 * mx)
            win_h = 270.0
            card_w = 242.0
            card_h = 242.0
            right_inset = 14.0
            card_x = win_w - card_w - right_inset if show_card else None
            body_w = (card_x - 56.0 - right_inset) if show_card else win_w - 2.0 * 56.0
            body_y = 26.0 if show_card else 38.0
            tool_y = 212.0
            name_top = False

        size = int(round(max(22.0, min(30.0, body_size * fw_text_scale()))))
        return {
            "portrait": portrait, "show_card": show_card, "name_top": name_top,
            "win_w": int(round(win_w)), "win_h": int(round(win_h)),
            "card_w": int(round(card_w)), "card_h": int(round(card_h)),
            "card_x": (int(round(card_x)) if card_x is not None else None),
            "body_w": int(round(body_w)), "body_y": int(round(body_y)),
            "tool_y": int(round(tool_y)), "body_size": size,
            "safe_w": safe_w, "margin_x": mx, "canvas_w": cw,
        }

    def fv_confirm_text(msg):
        if msg in FV_CONFIRM_MAP:
            return FV_CONFIRM_MAP[msg]
        # 兜底：任何未命中的英文一律给通用中文句，不许英文原样漏出；
        # 已经是中文（无拉丁字母）的消息原样返回。
        if msg and any((c.isascii() and c.isalpha()) for c in str(msg)):
            return "操作需要确认：确定后将执行该操作，未保存的进度可能丢失。"
        return msg

    def fv_notify_text(msg):
        if msg in FV_NOTIFY_MAP:
            return FV_NOTIFY_MAP[msg]
        if msg and any((c.isascii() and c.isalpha()) for c in str(msg)):
            return "提示：界面消息。"
        return msg

    # 回主菜单确认框的文案常量（与 layout.MAIN_MENU 同源），用于区分按钮文案
    FV_MAINMENU_CONFIRM = "Are you sure you want to return to the main menu?\nThis will lose unsaved progress."

    def fv_is_mainmenu_confirm(msg):
        return msg == FV_MAINMENU_CONFIRM


# ---------- 工具栏（底栏左下，图标 + 文字） ----------
# 参考 067 斜角·细线：每个功能都必须是可点的按钮，图标在前、文字在后，
# 不是一排裸文字。图标 32px，文字 24px，命中区由 padding 撑开。

style fv_hud_tool_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    padding (10, 7, 10, 7)

style fv_hud_tool_text is button_text:
    font gui.text_font
    size 24
    kerning 1
    color FV_DIM
    hover_color FV_INK
    selected_color FV_INK
    insensitive_color FV_FAINT

style fv_067_body is say_dialogue:
    color "#2a303a"


screen fv_hud_tool_row():

    $ _hud_skip = bool(config.skipping)
    $ _hud_afm = bool(preferences.afm_enable)

    hbox:
        spacing 16

        button:
            style "fv_hud_tool_button"
            action ShowMenu("history")
            hbox:
                spacing 9
                add FV_UI + "/icons/history.png" xysize (32, 32)
                text "回想" style "fv_hud_tool_text"

        button:
            style "fv_hud_tool_button"
            selected _hud_skip
            action Skip()
            hbox:
                spacing 9
                add FV_UI + "/ui_aux/status_skip.png" xysize (32, 32)
                text "跳过" style "fv_hud_tool_text"

        button:
            style "fv_hud_tool_button"
            selected _hud_afm
            action Preference("auto-forward", "toggle")
            hbox:
                spacing 9
                add FV_UI + "/ui_aux/status_auto.png" xysize (32, 32)
                text "自动" style "fv_hud_tool_text"

        button:
            style "fv_hud_tool_button"
            action Rollback()
            hbox:
                spacing 9
                add FV_UI + "/icons/arrow_left.png" xysize (32, 32)
                text "回退" style "fv_hud_tool_text"

        button:
            style "fv_hud_tool_button"
            action ShowMenu("save")
            hbox:
                spacing 9
                add FV_UI + "/icons/save.png" xysize (32, 32)
                text "存档" style "fv_hud_tool_text"

        button:
            style "fv_hud_tool_button"
            action ShowMenu("preferences")
            hbox:
                spacing 9
                add FV_UI + "/icons/settings.png" xysize (32, 32)
                text "设置" style "fv_hud_tool_text"


# ---------- 对白窗（v4 · 240 头像卡垂直居中 + 卡底文字层名牌 + 粗边液态玻璃） ----------
# 正文框 1680×270；右侧头像卡 242×242（xpos 1424, ypos 14，上/下/右三边距 14）；
# 头像内容 232×232；名字直接压在卡底文字层，无独立气泡框。
# 玻璃底 / 描边 / 占位块全部为离线烘焙静态贴图，运行时只做铺放，不做实时模糊。

screen say(who, what):

    style_prefix "say"

    $ _laneB_avatar = fv_resolve_avatar(who)
    $ _laneB_tag = FV_NAME_TO_TAG.get(who) or store.fv_speaker
    $ _laneB_has_who = who is not None
    $ _laneB_is_protagonist = _laneB_has_who and (_laneB_tag == FV_PROTAG_TAG)
    $ _laneB_has_portrait = bool(_laneB_avatar)
    # 所有说话人统一走卡位：有立绘用胸像，缺图才回退档案占位。
    $ _laneB_show_card = _laneB_has_who
    $ _laneB_layout = fv_say_layout(who, fv_dialogue_size())
    $ _laneB_body_w = _laneB_layout["body_w"]
    $ _laneB_body_size = _laneB_layout["body_size"]
    $ _pp = bool(_laneB_layout["portrait"])
    $ _laneB_portrait = None
    if _laneB_has_portrait:
        # 先按头肩方窗裁出胸像，再 cover 缩放到 232×232，卡内上/下/右留白同为 5px。
        $ _laneB_portrait = Transform(
            _laneB_avatar,
            crop=fv_bust_crop(_laneB_tag),
            xysize=(232, 232),
            fit="cover",
        )

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        yoffset -18
        xsize _laneB_layout["win_w"]
        ysize _laneB_layout["win_h"]
        if _pp:
            # 竖屏：侧卡已收，底图换用无烘焙头像占位的干净壳，不再透出右下占位块。
            background Frame("gui/fv_067/textbox_glass.png", 28, 28, 28, 28)
        else:
            background Transform(Frame(FV_UI + "/dialogue.png", 28, 28), alpha=0.95)
        padding (0, 0, 0, 0)

        fixed:

            if _laneB_show_card and not _pp:

                # 横屏：右侧头像卡贴窗右内缘，卡 242×242，上/下/右三边距 14。
                fixed:
                    xpos _laneB_layout["card_x"]
                    ypos 14
                    xysize (_laneB_layout["card_w"], _laneB_layout["card_h"])

                    add "gui/fv_067/portrait_card_270.png" xysize (242, 242)

                    if _laneB_has_portrait:
                        add AlphaMask(_laneB_portrait, "gui/fv_067/portrait_mask_232.png") xpos 5 ypos 5 xysize (232, 232)
                    else:
                        add "gui/fv_067/portrait_placeholder_232.png" xpos 5 ypos 5 xysize (232, 232)

                    add "gui/fv_067/portrait_overlay_270.png" xysize (242, 242)

                    # 名字压在卡底文字层，不挂独立气泡。
                    fixed:
                        xpos 7
                        ypos 179
                        xsize 228
                        ysize 49

                        text who id "who":
                            size 42
                            color FV_PAPER
                            outlines [(3, "#2e3440cc", 0, 0), (1, "#2e3440", 1, 1)]
                            xalign 0.5
                            yalign 0.5
                            text_align 0.5

            elif _pp and _laneB_has_who:

                # 竖屏：侧卡收起，名字条置顶左端，正文在其下铺开。
                fixed:
                    xpos 56
                    ypos 16
                    xsize (_laneB_layout["win_w"] - 112)
                    ysize 40

                    text who id "who":
                        size 34
                        color FV_PAPER
                        outlines [(3, "#2e3440cc", 0, 0), (1, "#2e3440", 1, 1)]
                        xalign 0.0
                        yalign 0.5
                        text_align 0.0

            # 正文：宽随窗 / 避让右卡；旁白回到窗宽铺排。
            text what id "what":
                style "fv_067_body"
                size _laneB_body_size
                color "#2a303a"
                xpos 56
                ypos _laneB_layout["body_y"]
                xsize _laneB_body_w
                line_spacing 8
                text_align 0.0

            # 工具栏：正文框左下，紧贴下缘，不压正文。
            fixed:
                xpos 44
                ypos _laneB_layout["tool_y"]
                use fv_hud_tool_row()


# ---------- quick_menu 置空：导航由自家工具栏承担 ----------

screen quick_menu():
    pass

screen quick_menu() variant "touch":
    pass


# ---------- 系统确认框（中文） ----------

screen confirm(message, yes_action, no_action):
    modal True
    zorder 110

    # [D12] 与取名 / 询问弹窗同一套模态遮罩：半透明暗层压在当前画面上，背景不切场景。
    add Solid("#0E0A08CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 640
        background "fv_slice_section"
        padding (30, 26, 30, 24)

        vbox:
            spacing 22

            text fv_confirm_text(message):
                size 22
                color FV_INK
                xalign 0.5

            hbox:
                spacing 20
                xalign 0.5

                $ _no_label = "返回" if fv_is_mainmenu_confirm(message) else "取消"

                textbutton "确定":
                    style "fv_btn"
                    text_style "fv_btn_text"
                    sensitive True
                    action [Play("sound", "audio/ui/confirm.wav"), yes_action]

                textbutton _no_label:
                    style "fv_btn"
                    text_style "fv_btn_text"
                    action no_action

    key "K_RETURN" action yes_action


# ---------- 跳过指示（中文） ----------

screen skip_indicator():
    fixed:
        add Solid("#0E1418E6") xalign 0.5 xoffset -160 ypos 36 ysize 48 xsize 320
        text "跳过中…":
            xalign 0.5
            ypos 36
            yoffset 12
            size 20
            color FV_GOLD


# ---------- 通知浮层（英文消息映射为中文） ----------

screen notify(message):
    if message:
        zorder 120

        frame:
            xalign 0.5
            ypos 96
            background "fv_slice_section"
            padding (22, 12, 22, 12)

            text fv_notify_text(message):
                size 19
                color FV_GOLD_SOFT

        # 通知条自动隐藏：3 秒后收起，避免与标题 / 分页条叠住不走
        timer 3.0 action Hide("notify")

