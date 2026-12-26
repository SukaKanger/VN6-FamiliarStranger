# VN6_旧识 BGM 槽定义（第三方 CC0 素材入库；来源 G:\UrbanBeasts_Music_CC0；素材自身 CC0 1.0 免署名可商用，项目本体为 MIT）
# 2026-12-11 BGM 重映射：21 个旧键名保留兼容，物理曲收敛到本部锁定的 8 首（见下注释）。
# 五类必需：title(menu) / daily(day) / tension(urgent,standoff) / emotional(lonely,memory,warm) / ending(*)
# 授权台账：docs\audio_license_ledger.md 与 qa\音乐授权台账_<VN>_20261130.csv
init offset = 4

# ── 本部锁定 8 首物理曲（02_最终分配表.md · VN6 行；不得借用其它作品切片）──
# A 主菜单  oga_BGM_Alpha.mp3                 SHA256-16 08CACC2B8195DD6E
# G 日常    oga_BGM_Gamma.mp3                 SHA256-16 FF1313DC5E2E3FD1
# P 悬疑    oga_S31-Night Prowler.ogg         SHA256-16 4EC459F8BB364E48
# T 紧张    oga_Alexander Ehlers - Twists.mp3 SHA256-16 649C6D0CC5355CB0
# E 情感    oga_BGM_Epsilon.mp3               SHA256-16 54BB43FF5F303F4A
# R 真结局  oga_Cyberpunk Moonlight Sonata v2.mp3   SHA256-16 C195845DAB8B18C1
# F 调查    oga_Forgoten_tombs_1.mp3           SHA256-16 989B26D4C6EC9FB9
# B 坏结局  oga_Cyberpunk Moonlight Sonata_0.mp3    SHA256-16 75DA0C212B36CAB3

define audio.bgm_title = "audio/bgm/oga_BGM_Alpha.mp3"                 # 主菜单 ← A  BGM_Alpha.mp3
define audio.bgm_day = "audio/bgm/oga_BGM_Gamma.mp3"                    # 日间/日常 ← G  BGM_Gamma.mp3
define audio.bgm_campus = "audio/bgm/oga_BGM_Gamma.mp3"                # 日常场景 ← G  BGM_Gamma.mp3
define audio.bgm_night = "audio/bgm/oga_S31-Night Prowler.ogg"          # 夜间/悬疑 ← P  S31-Night Prowler.ogg
define audio.bgm_investigate = "audio/bgm/oga_Forgoten_tombs_1.mp3"     # 调查 ← F  Forgoten_tombs_1.mp3
define audio.bgm_reveal = "audio/bgm/oga_Alexander Ehlers - Twists.mp3" # 揭示/转折 ← T  Twists.mp3
define audio.bgm_memory = "audio/bgm/oga_BGM_Epsilon.mp3"               # 回忆 ← E  BGM_Epsilon.mp3
define audio.bgm_warm = "audio/bgm/oga_BGM_Epsilon.mp3"                  # 温情 ← E  BGM_Epsilon.mp3
define audio.bgm_lonely = "audio/bgm/oga_BGM_Epsilon.mp3"               # 孤寂 ← E  BGM_Epsilon.mp3
define audio.bgm_suspense = "audio/bgm/oga_S31-Night Prowler.ogg"      # 悬疑 ← P  S31-Night Prowler.ogg
define audio.bgm_urgent = "audio/bgm/oga_Alexander Ehlers - Twists.mp3" # 紧张 ← T  Twists.mp3
define audio.bgm_ending_true = "audio/bgm/oga_Cyberpunk Moonlight Sonata v2.mp3"   # 真结局 ← R  Sonata v2.mp3
define audio.bgm_ending_bad = "audio/bgm/oga_Cyberpunk Moonlight Sonata_0.mp3"     # 坏结局 ← B  Sonata_0.mp3
define audio.bgm_ending_hidden = "audio/bgm/oga_Cyberpunk Moonlight Sonata_0.mp3"  # 隐藏结局 ← B  Sonata_0.mp3
define audio.bgm_rain = "audio/bgm/oga_S31-Night Prowler.ogg"           # 雨夜/悬疑 ← P  S31-Night Prowler.ogg
define audio.bgm_coda = "audio/bgm/oga_BGM_Epsilon.mp3"                  # 尾声 ← E  BGM_Epsilon.mp3
define audio.bgm_daily3 = "audio/bgm/oga_BGM_Gamma.mp3"                 # 日常备选 ← G  BGM_Gamma.mp3
define audio.bgm_daily4 = "audio/bgm/oga_BGM_Gamma.mp3"                 # 日常备选 ← G  BGM_Gamma.mp3
define audio.bgm_standoff1 = "audio/bgm/oga_Alexander Ehlers - Twists.mp3"   # 对峙 ← T  Twists.mp3
define audio.bgm_standoff2 = "audio/bgm/oga_Alexander Ehlers - Twists.mp3"   # 对峙 ← T  Twists.mp3
define audio.bgm_standoff3 = "audio/bgm/oga_Alexander Ehlers - Twists.mp3"   # 对峙 ← T  Twists.mp3
