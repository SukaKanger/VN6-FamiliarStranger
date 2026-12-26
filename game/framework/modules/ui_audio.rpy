# ============================================================
#  VN6《旧识》• 音效 / BGM 槽预编译
#  使用方式：play audio.sfx_<slot> / play audio.bgm_<slot>
#  正式音频同路径覆盖即可。
# ============================================================

init offset = 1

# 当前 BGM 槽位跟随存档；读档后由 after_load 重放，避免读档进游戏后音乐通道是空的。
default fv_bgm_key = None
default fv_last_bgm_error = None

define audio.sfx_door_open = "audio/sfx/door_open.wav"
define audio.sfx_door_slam = "audio/sfx/door_slam.wav"
define audio.sfx_lock_turn = "audio/sfx/lock_turn.wav"
define audio.sfx_footsteps = "audio/sfx/footsteps.wav"
define audio.sfx_paper_rustle = "audio/sfx/paper_rustle.wav"
define audio.sfx_phone_vibrate = "audio/sfx/phone_vibrate.wav"
define audio.sfx_recording_noise = "audio/sfx/recording_noise.wav"
define audio.sfx_impact = "audio/sfx/impact.wav"
define audio.sfx_glass_crack = "audio/sfx/glass_crack.wav"
define audio.sfx_wind = "audio/sfx/wind.wav"
define audio.sfx_rain = "audio/sfx/rain.wav"
define audio.sfx_heartbeat = "audio/sfx/heartbeat.wav"
define audio.sfx_chair_scrape = "audio/sfx/chair_scrape.wav"
define audio.sfx_keys_jingle = "audio/sfx/keys_jingle.wav"
define audio.sfx_alarm = "audio/sfx/alarm.wav"
define audio.sfx_breath = "audio/sfx/breath.wav"

# BGM 槽已移交 framework/work/work_music_vn6.rpy（第三方 CC0 素材入库，2026-11-30）
# 全部 BGM 为第三方 CC0 1.0 / 公有领域曲目（素材自身许可，非项目本体许可）。
# 来源、许可原文与哈希台账见 docs/audio_license_ledger.md；项目本体许可见根目录 LICENSE（MIT）。
# 2026-12-11 重映射：本部锁定 8 首；canonical 键供 story_wire 调用，legacy 键保留兼容旧探针。


init python:

    # 注意：本块禁止写裸 `import renpy.audio.music`。init python 以 store 为命名空间，
    # 裸包导入会把 store.renpy（导出代理，挂 music/context/load_module/has_screen 等一级别名）
    # 覆盖成纯 renpy 包，导致 common 层 00mixers/00library/00start 报 AttributeError。
    # 需要子模块时用 `from renpy.audio import music as _music` 别名形式，不触碰 store.renpy。
    from renpy.audio import music as _music

    # 场景 → 曲目。相同场景沿用同一首；章节切换才换曲，避免整部游戏一首循环。
    # 物理曲路径与 work_music_vn6.rpy 双处同名同路径，改一处必须同步另一处。
    FV_BGM = {
        # ── canonical 槽位键（story_wire 28 处调用使用）──
        "menu":          "audio/bgm/oga_BGM_Alpha.mp3",
        "daily":         "audio/bgm/oga_BGM_Gamma.mp3",
        "suspense":      "audio/bgm/oga_S31-Night Prowler.ogg",
        "tension":       "audio/bgm/oga_Alexander Ehlers - Twists.mp3",
        "emotional":     "audio/bgm/oga_BGM_Epsilon.mp3",
        "investigate":   "audio/bgm/oga_Forgoten_tombs_1.mp3",
        "ending_bad":    "audio/bgm/oga_Cyberpunk Moonlight Sonata_0.mp3",
        "ending_true":   "audio/bgm/oga_Cyberpunk Moonlight Sonata v2.mp3",

        # ── legacy 兼容键（旧探针/存档可能引用；不新增调用点）──
        "title":         "audio/bgm/oga_BGM_Alpha.mp3",
        "day":           "audio/bgm/oga_BGM_Gamma.mp3",
        "campus":        "audio/bgm/oga_BGM_Gamma.mp3",
        "daily3":        "audio/bgm/oga_BGM_Gamma.mp3",
        "daily4":        "audio/bgm/oga_BGM_Gamma.mp3",
        "night":         "audio/bgm/oga_S31-Night Prowler.ogg",
        "rain":          "audio/bgm/oga_S31-Night Prowler.ogg",
        "reveal":        "audio/bgm/oga_Alexander Ehlers - Twists.mp3",
        "urgent":        "audio/bgm/oga_Alexander Ehlers - Twists.mp3",
        "standoff1":     "audio/bgm/oga_Alexander Ehlers - Twists.mp3",
        "standoff2":     "audio/bgm/oga_Alexander Ehlers - Twists.mp3",
        "standoff3":     "audio/bgm/oga_Alexander Ehlers - Twists.mp3",
        "memory":        "audio/bgm/oga_BGM_Epsilon.mp3",
        "warm":          "audio/bgm/oga_BGM_Epsilon.mp3",
        "lonely":        "audio/bgm/oga_BGM_Epsilon.mp3",
        "coda":          "audio/bgm/oga_BGM_Epsilon.mp3",
        "ending_hidden": "audio/bgm/oga_Cyberpunk Moonlight Sonata_0.mp3",
    }

    def fv_bgm(key, fade=1.5, volume=0.55):
        """切 BGM：同一首不重开；缺文件静默跳过；交叉淡入淡出。
        fade 分档：常规 1.5 / 冲击·转折 0.6 / 收束 2.0。
        volume 仅作用 music 通道（relative_volume，0.5~0.6），不碰 voice 通道。
        注意：Ren'Py 8.5 的 music.play() 没有 `volume` 形参，必须用 `relative_volume=`；
        写成 `volume=` 会抛 TypeError 被 except 吞掉，导致整部静音但 lint 仍通过。"""
        path = FV_BGM.get(key, key)
        if not path:
            return False
        try:
            if not renpy.loadable(path):
                alt = path[:-4] + (".mp3" if path.lower().endswith(".ogg") else ".ogg")
                if renpy.loadable(alt):
                    path = alt
                else:
                    store.fv_last_bgm_error = "not loadable: %s" % path
                    return False
            store.fv_bgm_key = key
            cur = _music.get_playing(channel="music")
            if cur:
                norm = str(cur).replace("\\", "/")
                if norm == path or norm.endswith("/" + path) or norm.endswith(path):
                    return True
            _music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=fade, relative_volume=volume)
            return True
        except Exception as e:
            store.fv_last_bgm_error = "%r (%r)" % (path, e)
            return False

    def fv_bgm_resume():
        """读档后恢复当前章节 BGM；没有记录（老存档 / 主菜单）则不动。"""
        key = getattr(store, "fv_bgm_key", None)
        if key:
            return fv_bgm(key, fade=0.0)
        return False

    def fv_bgm_stop(fade=1.5):
        """静默 BGM 通道：当前在播才淡出停止；无在播曲目时静默跳过。
        供结局场景尾部收尾使用，不参与同曲幂等判断。"""
        try:
            if _music.get_playing(channel="music"):
                _music.stop(channel="music", fadeout=fade)
            return True
        except Exception:
            return False


label after_load:
    # 读档时 Ren'Py 不保证 music 通道恢复到存档时的曲目；按存档里的 fv_bgm_key 重放。
    $ fv_bgm_resume()
    return
