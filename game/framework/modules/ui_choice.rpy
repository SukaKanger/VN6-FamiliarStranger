# ---------- 选项屏（v2 · 实测文本高度动态排布） ----------
# 排布口径（虚拟画布随核心层自适应：横屏 1920–2520、竖屏 1080×1620）：
#   1. 先按按钮内容宽度实测每条文案换行后的渲染高度，再给按钮分配显式 ysize；
#   2. 最大宽度 / 安全带由核心层 fw_choice_band() 按当前画布实算；文案在内容宽内
#      逐字换行，多行展开不截断、不省略；纵向最小间距 14；
#   3. 选项块落在对白框上方安全带；一屏放不下时进纵向滚动（不做分页）；
#   4. zorder 10：高于对白窗 / 工具栏，低于 confirm(110) / notify(120)。

init python:

    def fv_choice_layout(items):
        """实测每条选项文案在限定宽度内换行后的渲染高度，返回布局表。

        口径与下方样式一致：字号 26、行间距 6、按钮 xpadding 24 / ypadding 10；
        内容宽 = 按钮宽 - 2*xpadding。安全带 / 最大按钮宽由核心层 fw_choice_band()
        按当前画布（横屏 / 竖屏）实算。
        """
        band = fw_choice_band()

        max_w = band["max_w"]
        text_size = 26
        line_spacing = 6
        xpad = 24
        ypad = 10
        gap = band["gap"]
        content_w = max_w - 2 * xpad

        rows = []
        total_h = 0
        for caption, action, kw in items:
            t = Text(
                caption,
                size=text_size,
                line_spacing=line_spacing,
                kerning=1.0,
                font=gui.text_font,
            )
            _tw, th = t.size(content_w, 4096)
            # 底板切片余量 + 4px 安全间隙；命中区抬到 FW_TOUCH_MIN（44dp 等效）。
            btn_h = max(th + 2 * ypad + 4, FW_TOUCH_MIN)
            rows.append({
                "caption": caption,
                "action": action,
                "kw": kw,
                "btn_h": btn_h,
                "content_w": content_w,
            })
            total_h += btn_h

        band_top = band["band_top"]
        band_bottom = band["band_bottom"]
        band_h = band["band_h"]
        need_h = total_h + gap * max(0, len(rows) - 1)
        return {
            "rows": rows,
            "max_w": max_w,
            "content_w": content_w,
            "band_top": band_top,
            "band_bottom": band_bottom,
            "band_h": band_h,
            "gap": gap,
            "overflow": need_h > band_h,
            "total_h": total_h,
            "need_h": need_h,
        }


style fv_choice_btn is button:
    background Frame(FV_UI + "/choice.png", 16, 16, 16, 16)
    hover_background Frame(FV_UI + "/choice_hover.png", 16, 16, 16, 16)
    selected_background Frame(FV_UI + "/choice_selected.png", 16, 16, 16, 16)
    insensitive_background Frame(FV_UI + "/choice_disabled.png", 16, 16, 16, 16)
    xpadding 24
    ypadding 10

style fv_choice_btn_text is button_text:
    font gui.text_font
    size 26
    kerning 1.0
    line_spacing 6
    textalign 0.5
    xalign 0.5
    color FV_INK
    hover_color FV_GOLD
    selected_color FV_GOLD
    insensitive_color FV_DIM


screen choice(items):
    zorder 10

    $ _cl = fv_choice_layout(items)
    $ store._cl_rows_log = (getattr(store, "_cl_rows_log", None) or []) + [[(r["caption"], r["btn_h"]) for r in _cl["rows"]]]
    $ store._cl_debug = {"max_w": _cl["max_w"], "content_w": _cl["content_w"], "band_top": _cl["band_top"], "band_h": _cl["band_h"], "gap": _cl["gap"], "overflow": _cl["overflow"], "total_h": _cl["total_h"], "need_h": _cl["need_h"], "rows": [{"caption": r["caption"], "btn_h": r["btn_h"]} for r in _cl["rows"]]}
    vbox:
        spacing _cl["gap"]
        xalign 0.5
        ypos int(_cl["band_top"] + _cl["band_h"] / 2.0)
        yanchor 0.5

        for i, row in enumerate(_cl["rows"]):
            textbutton row["caption"]:
                action row["action"]
                style "fv_choice_btn"
                text_style "fv_choice_btn_text"
                xsize int(_cl["max_w"])
                text_size 26
                text_xalign 0.5
                at fv_row_in(fv_stagger(i)), fv_nudge(12)
