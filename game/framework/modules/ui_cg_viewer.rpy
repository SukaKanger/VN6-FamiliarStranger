# ============================================================
#  CG 全屏查看器（VN6 · 移植自 VN4 基准样板）
#  ------------------------------------------------------------
#  · 画廊已解锁卡片进入；未解锁 / blocked 卡片在画廊层即锁定，不可进入本屏；
#    本屏另做兜底：锁定或 blocked 时只显占位，不崩、不挂正文图。
#  · 右上三钮：动态 / 静态 / 隐藏GUI；默认静态。
#      - 动态：有对应 WebM(VP9) 资源才可点；缺资源置灰并提示「待补」，不报错。
#        VN6 本轮仅静态高清入库，动态原档为 mp4、未入包，故动态钮全部置灰。
#      - 隐藏GUI：只留 CG；画面任意处点击一次恢复三钮。
#      - Esc 或鼠标右键退出查看器。
#  · 画幅适配：
#      - 16:9（1920×1080）：2400×1080 源按 1920×1080 横向裁切，焦点逐张配置；
#      - 20:9（2400×1080）：全画幅不裁、不变形；
#      - 21:9（2520×1080）：cover 安全裁切。
#  焦点表在作品配置 WORK_CG_FOCUS；left/center/right = 源图左裁 0/240/480 px。
# ============================================================

init offset = 2

init python:

    def fv_cg_static_path(cid):
        return "images/cg/%s.webp" % cid

    def fv_cg_motion_path(cid):
        for ext in ("webm", "mp4"):
            p = "images/cg_motion/%s.%s" % (cid, ext)
            try:
                if renpy.loadable(p):
                    return p
            except Exception:
                pass
        return "images/cg_motion/%s.webm" % cid
    def fv_cg_has_motion(cid):
        for ext in ("webm", "mp4"):
            try:
                if renpy.loadable("images/cg_motion/%s.%s" % (cid, ext)):
                    return True
            except Exception:
                pass
        return False
    def fv_cg_focus_x(cid):
        """16:9 裁切左裁像素（源图 2400 宽 → 1920 宽，余量 480px）。"""
        table = getattr(store, "WORK_CG_FOCUS", {}) or {}
        entry = table.get(cid, ("center", ""))
        f = entry[0] if isinstance(entry, (tuple, list)) else entry
        if f == "left":
            return 0
        if f == "right":
            return 480
        if f == "center":
            return 240
        try:
            return min(480, max(0, int(f)))
        except Exception:
            return 240


screen fv_cg_viewer(cg, v_gui=True):

    default v_mode = "static"
    # v_gui 是入参（只读初值）；可切换的 GUI 态落到 default 变量上，
    # 否则 SetScreenVariable 改写入参不被优化后的屏幕识别，隐藏/恢复不生效。
    default _v_gui = v_gui

    $ has_motion = fv_cg_has_motion(cg)
    $ tier = fw_canvas_tier()
    $ fx = fv_cg_focus_x(cg)
    $ unlocked = cg in (persistent.vn6_cg or set())
    $ blocked = fv_cg_status(cg) == "blocked"

    # 压暗底，避免画廊残影透出
    add Solid("#000000")

    if unlocked and not blocked:

        if v_mode == "motion" and has_motion:
            add cg + "_motion":
                xysize (FV_VIEW_W, FV_VIEW_H)
                fit "contain"
                xalign 0.5
                yalign 0.5
        elif tier == "16:9":
            # 2400×1080 源 → 1920×1080 裁切；fx 为左裁像素（0–480）。
            add Transform(fv_cg_static_path(cg),
                          crop=(fx, 0, 1920, 1080),
                          xysize=(FV_VIEW_W, FV_VIEW_H),
                          xalign=0.5, yalign=0.5)
        elif tier == "20:9":
            # 同画幅全画幅：不裁、不变形。
            add Transform(fv_cg_static_path(cg),
                          xysize=(FV_VIEW_W, FV_VIEW_H),
                          fit="contain",
                          xalign=0.5, yalign=0.5)
        else:
            # 21:9 及其余宽幅：cover 安全裁切。
            add Transform(fv_cg_static_path(cg),
                          xysize=(FV_VIEW_W, FV_VIEW_H),
                          fit="cover",
                          xalign=0.5, yalign=0.5)

    else:
        # 锁定 / blocked 兜底：只显锁定占位，不崩、不挂正文图。
        add Solid(FV_PANEL_HI) xysize (FV_VIEW_W, FV_VIEW_H) alpha 0.18
        vbox:
            xalign 0.5
            yalign 0.5
            spacing 12
            text "未解锁":
                style "fv_card_sub"
                xalign 0.5
            if blocked:
                text fv_cg_judgment(cg).get("conflict", ""):
                    style "fv_card_sub"
                    xalign 0.5
                    color FV_DIM

    if _v_gui:

        # 右上三钮，落在安全区内，不遮画面主体。
        hbox:
            xalign 1.0
            xoffset -int(fw_margin_x())
            ypos int(fw_margin_y())
            spacing 12

            textbutton ("动态" if has_motion else "动态（待补）"):
                style "fv_btn"
                text_style "fv_btn_text"
                sensitive has_motion
                if has_motion:
                    action SetScreenVariable("v_mode", "motion")
                else:
                    action Notify("动态 CG 待补")

            textbutton "静态":
                style "fv_btn"
                text_style "fv_btn_text"
                action SetScreenVariable("v_mode", "static")

            textbutton "隐藏GUI":
                style "fv_btn"
                text_style "fv_btn_text"
                action SetScreenVariable("_v_gui", False)

    else:

        # 隐藏 GUI 后：全屏点击层，点任意处恢复三钮。
        button:
            xfill True
            yfill True
            background None
            action SetScreenVariable("_v_gui", True)

    # Esc / 右键退出查看器。
    key "K_ESCAPE" action Hide("fv_cg_viewer")
    key "mouseup_3" action Hide("fv_cg_viewer")
