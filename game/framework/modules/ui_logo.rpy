# ============================================================
#  FluffVN 引擎 · 标题标识（统一放大 + 官方稿/遮罩双路工厂）
#  ------------------------------------------------------------
#  本作 scheme = official_alpha：主菜单 / 关于 / Loading 预热挂官方锁定稿
#  WORK_LOGO_OFFICIAL（透明底合成 PNG）；WORK_LOGO_SRC / WORK_LOGO_MASK 仅留配置与未挂载金光层。
#  几何统一走 fv_logo_layout()：按可见 alpha 包围盒去透明边等比换算，
#  横屏宽占比对标 VN3（宽≈0.56、目标 0.58、高上限 0.40），竖屏放宽到安全宽；
#  不在屏内写死像素，不拉伸。
# ============================================================

init python:

    import math as _fv_math

    FV_LOGO_PERIOD = 762
    FV_LOGO_GOLD = "images/ui/gold_flow_762.png"

    def fv_logo_layout():
        """Logo 可见包围盒去透明边后的摆放几何（作品级参数位，不在屏内写死）。

        返回 crop（相对源画布的包围盒）、zoom、显示宽高、中心 x 与顶边距。
        放大规则对标 VN3《光蚀之处》实测占比（横屏 宽/屏宽≈0.56、高/屏高≈0.35），
        由核心层 fw_logo_target() 给比例；按 bbox 等比换算，宽高互相钳制，不拉伸。
        WORK_LOGO_BBOX / WORK_LOGO_CENTER_X 仍可作品级覆盖。
        """
        bbox = tuple(getattr(store, "WORK_LOGO_BBOX", None) or (0, 0, WORK_LOGO_W, WORK_LOGO_H))
        bx, by, bw, bh = bbox
        bw = float(bw) if bw > 0 else float(WORK_LOGO_W)
        bh = float(bh) if bh > 0 else float(WORK_LOGO_H)
        aspect = bw / bh

        m = fw_metrics()
        target = fw_logo_target()
        anc = fw_menu_anchors()

        center_x = getattr(store, "WORK_LOGO_CENTER_X", None)
        if center_x is None:
            center_x = anc["logo_center_x"]
        # 核心锚点横屏给的是绝对 px 中心；这里归一化为 0..1 比例，供 xalign 与包围盒计算共用。
        if center_x is not None and center_x > 1.0:
            center_x = center_x / m["cw"]
        top = anc["logo_top"]

        if m["portrait"]:
            # 竖屏：以安全宽 × 目标宽占比定宽，高度受竖屏高上限钳制。
            dw = m["safe_w"] * target["w_ratio"]
            dh = dw / aspect
            h_cap = m["ch"] * target["h_max"]
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
            h_px = int(_fv_math.floor(max(0.0, dh)))
            w_px = int(_fv_math.floor(h_px * aspect))
            return {
                "crop": bbox,
                "zoom": h_px / bh,
                "w": w_px,
                "h": h_px,
                "center_x": center_x,
                "top": int(_fv_math.floor(top)),
                "ratio_w": w_px / m["cw"],
                "ratio_h": h_px / m["ch"],
            }
        else:
            # 横屏：以屏宽 × 目标宽占比定宽（对标 VN3 宽 0.561），高度受
            # 横屏高上限兜底；窄字形放宽高上限后宽度仍达标，宽字形不超高。
            dw = m["cw"] * target["w_target"]
            dh = dw / aspect
            h_cap = m["ch"] * target["h_max"]
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
            w_cap = m["cw"] * target["w_max"]
            if dw > w_cap:
                dw = w_cap
                dh = dw / aspect

            # 阻挡块钳制：LOGO 包围盒不得与导航/进度卡/外链相交，留 24px 间距；
            # 同时整幅落在可见带内。超宽档 tall LOGO 下探到右列时，按阻挡块上沿收高。
            gap = 24.0
            vtop, vbot = m["vis_top"], m["vis_bot"]
            blockers = [anc["nav_rect"], anc["card_rect"], anc["promo_rect"]]
            lx = center_x * m["cw"] if center_x is not None else m["cw"] / 2.0
            for _ in range(2):
                lx0, lx1 = lx - dw / 2.0, lx + dw / 2.0
                dh_max = vbot - gap - top
                for br in blockers:
                    bx0, by0, bx1, by1 = br
                    if lx1 > bx0 + gap and lx0 < bx1 - gap:
                        dh_max = min(dh_max, by0 - gap - top)
                if dh <= dh_max:
                    break
                dh = max(0.0, dh_max)
                dw = dh * aspect
            top = max(top, vtop + gap)

            # 高上限按像素向下取整，禁止四舍五入把高顶出 h_max 占比：
            # 像素高严格小于 h_max；16:9 基准档另加 560px 绝对顶。宽由高按
            # 等比反推，再守一次宽下限 w_min；若反推宽跌破下限则按宽下限反推高。
            h_cap_px = int(_fv_math.floor(m["ch"] * target["h_max"]))
            if float(h_cap_px) / m["ch"] >= target["h_max"]:
                h_cap_px -= 1
            if not m["portrait"] and m.get("mode") == "base":
                h_cap_px = min(h_cap_px, 560)

            h_px = int(_fv_math.floor(max(0.0, dh)))
            h_px = min(h_px, h_cap_px)
            w_px = int(_fv_math.floor(h_px * aspect))

            w_min = m["cw"] * target.get("w_min", 0.56)
            if w_px < w_min:
                w_px = int(_fv_math.floor(w_min))
                h_px = min(int(_fv_math.floor(w_px / aspect)), h_cap_px)
                w_px = int(_fv_math.floor(h_px * aspect))

            zoom = h_px / bh

            return {
                "crop": bbox,
                "zoom": zoom,
                "w": w_px,
                "h": h_px,
                "center_x": center_x,
                "top": int(_fv_math.floor(top)),
                "ratio_w": w_px / m["cw"],
                "ratio_h": h_px / m["ch"],
            }

    def fv_logo_displayable():
        """LOGO 源显示件：主菜单 / 关于 / Loading 预热统一挂官方透明稿 WORK_LOGO_OFFICIAL。

        几何由 fv_logo_layout() 的 crop / xysize 在屏内统一施加，这里只给源件。
        旧 SRC/MASK 仅保留在配置与未挂载的装饰金光层，不在显示路径上。
        """
        off = getattr(store, "WORK_LOGO_OFFICIAL", None)
        if off and renpy.loadable(off):
            return renpy.easy.displayable(off)
        return renpy.easy.displayable(off)

    def _fv_logo_reduce():
        rf = getattr(store, "fv_reduce", None)
        return bool(rf()) if callable(rf) else False

    def fv_title_breathe_guard():
        """标题呼吸：减少动态时回落静态 fv_flat，否则挂呼吸变换。"""
        if _fv_logo_reduce():
            return store.fv_flat
        return store.fv_title_breathe

    def fv_gold_flow_guard(which="a"):
        """金光流动：减少动态时回落静态 fv_static_zoom；本对图像当前未被挂载。"""
        if _fv_logo_reduce():
            return store.fv_static_zoom
        return store.fv_gold_flow_a if which == "a" else store.fv_gold_flow_b


# 一层：暗金大理石，10 秒走一个周期（肉眼能看出在流）
transform fv_gold_flow_a:
    xoffset 0
    linear 10.0 xoffset -762
    repeat

# 二层：另一相位、更慢，叠出缓慢游走的高光
transform fv_gold_flow_b:
    xoffset -320
    linear 17.0 xoffset -1082
    repeat

image fv_logo_gold_base = Transform(
    AlphaMask(At(FV_LOGO_GOLD, fv_gold_flow_a), WORK_LOGO_MASK),
    crop=(0, 0, WORK_LOGO_W, WORK_LOGO_H))

image fv_logo_gold_sheen = Transform(
    AlphaMask(At(FV_LOGO_GOLD, fv_gold_flow_b), WORK_LOGO_MASK),
    crop=(0, 0, WORK_LOGO_W, WORK_LOGO_H),
    alpha=0.30,
    blend="add")

image fv_title_logo = Fixed(
    "fv_logo_gold_base",
    "fv_logo_gold_sheen",
    xysize=(WORK_LOGO_W, WORK_LOGO_H))

# 呼吸：只动透明度，不动缩放，避免每帧重采样
transform fv_title_breathe:
    alpha 0.94
    linear 7.0 alpha 1.0
    linear 7.0 alpha 0.94
    repeat
