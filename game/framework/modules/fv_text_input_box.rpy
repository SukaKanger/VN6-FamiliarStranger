# ============================================================
#  FluffVN shared UI · 通用文本输入框（取名 / 命名 / 短输入复用）
#  ------------------------------------------------------------
#  职责：
#   · 抽出各作品取名屏重复的“标题 + 姓前缀 + 输入行 + 确认 / 返回”骨架；
#   · 输入长度、中文 / 英文 / 数字 / 下划线、留空兜底、持久化键一律由调用方
#     提交函数（本部 fv_stage_player_name）处理，本组件不写 persistent、不新增键；
#   · 配色 / 底板 / 按钮全部走本部 FV_* 令牌与既有皮肤样式，不硬编码颜色尺寸。
#
#  调用方（ui_name.rpy）只传文案、初始值、提交与收尾动作；交互口径沿用既有
#  取名屏：1–4 字、留空走默认名、确认后落本部前缀持久化键。
# ============================================================

init offset = 2


screen fv_text_input_box_legacy(title_en="", title_zh="", prefix="", prefix_phrase="",
        free_phrase="", hint="", initial="默", maxlen=4,
        prefix_bg=FV_PANEL_HI, input_bg=FV_PANEL,
        confirm_label="确认", cancel_label="返回",
        on_confirm=NullAction(), confirm_tail=NullAction(), on_cancel=NullAction()):

    modal True
    zorder 90

    default box_value = initial
    on "show" action SetScreenVariable("box_value", initial)

    # 全屏压暗 veil
    add Solid("#0E0A08CC")

    frame:
        background "fv_slice_section"
        xalign 0.5
        yalign 0.5
        xsize 820
        ysize 530
        padding (54, 44, 54, 34)

        vbox:
            spacing 14

            if title_en:
                text title_en:
                    size 14
                    color FV_GOLD_SOFT
                    kerning 4

            if title_zh:
                text title_zh:
                    size 38
                    color FV_PAPER
                    kerning 6

            add Solid(FV_GOLD) xsize 96 ysize 2

            null height 6

            if prefix_phrase:
                text prefix_phrase:
                    size 20
                    color FV_INK
                    line_spacing 6
            elif free_phrase:
                text free_phrase:
                    size 20
                    color FV_INK
                    line_spacing 6

            if hint:
                text hint:
                    size 15
                    color FV_DIM

            null height 4

            hbox:
                spacing 10
                yalign 0.5

                if prefix:
                    frame:
                        xysize (78, 66)
                        background Solid(prefix_bg)
                        text prefix:
                            size 38
                            color FV_GOLD
                            xalign 0.5
                            yalign 0.5
                            kerning 2

                frame:
                    xysize (566, 66)
                    background Solid(input_bg)
                    padding (18, 8)
                    input:
                        value VariableInputValue("box_value")
                        length maxlen
                        copypaste True
                        color FV_PAPER_HI
                        size 34
                        xalign 0.0
                        yalign 0.5

            null height 8

            hbox:
                spacing 20
                yalign 0.5

                textbutton confirm_label:
                    style "fv_btn"
                    text_style "fv_btn_text"
                    action [Function(on_confirm, box_value), confirm_tail]
                    text_size 22

                textbutton cancel_label:
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    action on_cancel
                    text_size 19
