# ============================================================
#  VN6《旧识》• 主题层（浅色纸感 · Familiar Stranger）
#  ------------------------------------------------------------
#  皮肤素材：images/ui/vn6/（dialogue / choice / primary / ghost /
#  save_slot / confirm / panel / aux / icons），切片与配色取自本部令牌。
#  动效一律缓动；减少动画时由调用点改挂 fv_flat。
# ============================================================

init offset = 1

define FV_UI = "images/ui/vn6"

# 分区板 / 纸卡：主菜单进度、设置底栏、关于强调块、通知条
image fv_slice_section = Frame(FV_UI + "/panel.png", 24, 24, 24, 24)
image fv_slice_paper   = Frame(FV_UI + "/panel.png", 24, 24, 24, 24)

# 存档槽 / 章节行 / 未解锁卡：vn6 save_slot 四态
image fv_card_dark       = Frame(FV_UI + "/save_slot.png", 28, 28, 28, 28)
image fv_card_dark_hover = Frame(FV_UI + "/save_slot_hover.png", 28, 28, 28, 28)
image fv_card_dark_select= Frame(FV_UI + "/save_slot_locked.png", 28, 28, 28, 28)


# ---------- 品牌卡 / 氛围层保留变换 ----------

# 白天把原书法 logo 提亮成奶油纸色
transform fv_title_cream:
    matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(0.35)

# 「一个一个字往上顺序跃动」：单字上跳 0.16s，回位 0.16s，整串循环
transform fv_char_hop(delay=0.0, total=1.8, amp=-7):
    yoffset 0
    pause delay
    ease 0.16 yoffset amp
    ease 0.16 yoffset 0
    pause (total - delay - 0.32)
    repeat

# 启动 logo：轻微上浮 + 淡入，定格
transform fv_brand_in:
    alpha 0.0
    zoom 0.97
    yoffset 12
    ease 0.60 alpha 1.0 zoom 1.0 yoffset 0

transform fv_brand_flat:
    alpha 1.0
    zoom 1.0

transform fv_static_zoom:
    zoom 1.0

transform fv_static_drift:
    alpha 0.30

transform fv_static_lamp:
    alpha 0.50


# ---------- 全局按钮：vn6 ghost 四态 ----------
style button:
    background Frame(FV_UI + "/button_ghost.png", 18, 18, 18, 18)
    hover_background Frame(FV_UI + "/button_ghost_hover.png", 18, 18, 18, 18)
    selected_background Frame(FV_UI + "/button_ghost_pressed.png", 18, 18, 18, 18)
    insensitive_background Frame(FV_UI + "/button_ghost_disabled.png", 18, 18, 18, 18)
    hover_sound "audio/ui/hover.wav"
    activate_sound "audio/ui/click.wav"

style button_text:
    font gui.text_font
    color FV_INK
    hover_color FV_GOLD
    selected_color FV_GOLD
    insensitive_color FV_DIM

style choice_button:
    background Frame(FV_UI + "/choice.png", 16, 16, 16, 16)
    hover_background Frame(FV_UI + "/choice_hover.png", 16, 16, 16, 16)


# ---------- 常用样式 ----------

style fv_text is default:
    font gui.text_font
    color FV_INK
    size 24

style fv_small is fv_text:
    size 17
    color FV_DIM

style fv_card_sub is fv_text:
    size 17
    color FV_DIM

style fv_title is fv_text:
    size 46
    color FV_GOLD_SOFT

# 主菜单竖排按钮：纯文字行，悬停变色；背景随夜间场景透出
style fv_menu_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xsize 286
    ysize 66
    left_padding 8
    right_padding 4
    ypadding 0

style fv_menu_button_text is button_text:
    font gui.bold_text_font
    size 41
    kerning 0.5
    bold False
    color FV_PAPER
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD_SOFT
    insensitive_color FV_DIM
    text_align 0.0
    xalign 0.0
    yalign 0.5
    yoffset 0

# 游戏内菜单导航行：vn6 tab 三态
style fv_nav_button is button:
    background Frame(FV_UI + "/tab.png", 12, 12, 12, 12)
    hover_background Frame(FV_UI + "/tab_hover.png", 12, 12, 12, 12)
    selected_background Frame(FV_UI + "/tab_active.png", 12, 12, 12, 12)
    insensitive_background None
    xsize 262
    ysize 60
    left_padding 30
    right_padding 14

style fv_nav_button_text is button_text:
    font gui.text_font
    size 22
    kerning 1.5
    color FV_DIM
    hover_color FV_INK
    selected_color FV_INK
    xalign 0.0
    yalign 0.5

# 退出：常态 / 悬停 / 选中都不挂底块，只靠文字变色
style fv_nav_button_quiet is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xsize 262
    ysize 60
    left_padding 30
    right_padding 14

# 面板内主按钮：vn6 primary 四态（深墨底，浅色字）
style fv_btn is button:
    background Frame(FV_UI + "/button_primary.png", 20, 20, 20, 20)
    hover_background Frame(FV_UI + "/button_primary_hover.png", 20, 20, 20, 20)
    selected_background Frame(FV_UI + "/button_primary_pressed.png", 20, 20, 20, 20)
    insensitive_background Frame(FV_UI + "/button_primary_disabled.png", 20, 20, 20, 20)
    xpadding 20
    ypadding 7

style fv_btn_text is button_text:
    font gui.text_font
    size 19
    kerning 1.0
    color FV_PAPER
    hover_color FV_PAPER_HI
    selected_color FV_PAPER_HI
    insensitive_color FV_DIM

# 次级入口 / 平台链接：不挂纸条，只用配色文字
style fv_quick_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 2
    ypadding 2

style fv_quick_button_text is button_text:
    font gui.text_font
    size 18
    kerning 1.4
    color FV_DIM
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD
    insensitive_color FV_FAINT

# 滑条：vn6 细轨 + 小滑钮
style fv_bar is bar:
    ysize 14
    left_bar Frame(FV_UI + "/ui_aux/bar_fill.png", 6, 0)
    right_bar Frame(FV_UI + "/ui_aux/bar_track.png", 6, 0)
    thumb Transform(FV_UI + "/ui_aux/slider_thumb.png", zoom=0.55)
    thumb_offset 7

# 滚动条
style game_menu_vscrollbar:
    xsize 8
    base_bar Frame(FV_UI + "/ui_aux/bar_track.png", 4, 4)
    thumb Frame(FV_UI + "/ui_aux/scroll_thumb.png", 4, 4)

style vscrollbar:
    xsize 8
    base_bar Frame(FV_UI + "/ui_aux/bar_track.png", 4, 4)
    thumb Frame(FV_UI + "/ui_aux/scroll_thumb.png", 4, 4)


screen fv_line(w=600, h=2, color=FV_GOLD_DIM):
    add Solid(color) xysize (w, h) alpha 0.55 xalign 0.5
