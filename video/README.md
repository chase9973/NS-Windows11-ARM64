# Switch V2 × Windows 11 ARM64 — 6 分钟视频（作者：秋实chasE）

成片：Windows11_SwitchV2_6min_秋实chasE_最终版_2.4GHz.mp4（1920×1080 / 30fps / H.264 + AAC / 6:01）
封面：cover.jpg
字幕：subs.srt（可上传）、subs.ass（烧录用）
分镜与台词：../视频脚本与分镜.md
发布文案：发布文案.md

## 结构（对齐参考 BV1c3WU6YEPB 的三段式）

- 00:00 冷开场 + 实际成果展示（到 02:02）
  - 实拍素材：秋实chasE 提供的 1:40 竖屏 Switch V2 画面（启动 → 桌面 → 设置 → 设备管理器 → 任务管理器）
  - 结果卡：GPU .161 / CPU 2400MHz / 风扇 / Joy-Con / WiFi / 蓝牙 / 音频
  - 修复前：三张设备管理器实拍（风扇 0x1F、Joy-Con 感叹号 + 未知设备、JPWR 返回 0）
- 02:03 理论实现（到 04:23）
  - 启动链 Hekate → BL31 → shim → UEFI → Windows；DSDT 五个 ACPI 设备
  - 为什么只有 KMD 会黑屏：DWM / WDDM / D3D UMD
  - 完整链路：DWM → tgd3d → NVK → KMD .161 → GM20B
  - native submit / AllowNativeBoot / TgGpuBootTest161.bin / UMD·ICD 注册
  - 三个卡点：GPI0 八中断、JPWR 主板 ID 0x4A430002、SwitchBacklight 名称冲突
  - 2.4GHz 参数与三层验证
- 04:23 项目贡献与感谢名单（到 06:01）
  - 我们补的四块：ACPI/DSDT、风扇冲突、ARM64 构建链、启动/安装/整合
  - 感谢上游：ruje0504-2 / 滴滴滴耶耶、WinX、Mesa/NVK/nouveau、Hekate/CTCaer、Atmosphere、Switchroot/Linux Tegra、EDK2、工具链、DeepSeek、所有开源贡献者
  - 05:25 项目作者：秋实chasE
  - 路线图、CTA
  - 已按要求删除免责声明页、删除“测试人员/测试与反馈者”相关内容；页脚只保留 “EXPERIMENTAL · 非官方项目”

## 音频

- 旁白：edge-tts / zh-CN-YunjianNeural（AI 男声），逐段生成后按时间线拼接
- BGM：Python 合成的轻量科技氛围（无版权音乐素材）
- 实测响度：mean -20.4 dB，peak -0.5 dB 左右；旁白为主、BGM 更低

## 素材与制作

- 本地实拍：C:\Users\Administrator\Downloads\studio_video_1797250189647.mp4（1080×1920，1:39.77）
- 修复前截图：用户对话中的三张设备管理器实拍（assets/shots）
- 幻灯片：PIL 生成 23 张 1920×1080（slides/）
- 分段渲染：ffmpeg（static slide / 竖屏实拍嵌入右侧 506×900）
- 字幕：ASS/SRT，按子句换行，烧录进成片；最多两行
- 参考：B站 BV1c3WU6YEPB（3 个分P，5:51，深色科技风幻灯片 + 竖屏实拍 + AI 旁白）

## 制作脚本（可复现/可改）

- scripts/narration.json：逐段旁白与素材起点
- scripts/gen_tts.py：生成 AI 语音（需 edge-tts + 网络）
- scripts/make_slides.py：生成全部幻灯片
- scripts/build_video.py：时间线、字幕、混音、分段渲染、合成
- scripts/refinal.py：只重做字幕与最终压制
- timeline.json / audio/ / videos/ / slides/：中间产物

## 需要确认或补充的点

1. 风扇/手柄的结论来自驱动状态与日志（switchfan 1.0.0.39 SymbolicLinkStatus=0、BacklightAvailable=1；JoyCon VHF HID 已创建、Board ID 0x4A430002），没有风扇/手柄的实拍镜头。若实际按键/手动调速有出入，或补拍素材，可以替换重出。
2. 温度传感器仍有 0xC00000B5；视频里已注明“温度数据待完善”，自动温控不作为已完全验证的结果。
3. 结尾的 “GitHub · 安装说明见简介” 是占位；把仓库地址/二维码发我，可以替换到结束卡与简介。
4. 感谢名单按实际用到的项目整理；Atmosphere 属于卡片上的 Switch 生态，若严格只列 Windows 链路用到的项目，可以删掉并重出 TTS/字幕。
5. 最终档位为 2.4GHz：1.78 / 2.4 / 2.6 三个 loader 都验证过；2.6GHz 在 GPU 同时开启时高负载不稳定，2.4GHz + GPU 经压力和日常验证稳定。
6. 项目作者：秋实chasE（发起、实现、整合、测试）。

## 修改方式

- 改旁白：编辑 scripts/narration.json → 运行 gen_tts.py → make_slides.py（若改了画面）→ build_video.py
- 只改字幕/文案：编辑 narration.json 后，可直接改 subs.srt/subs.ass 并用 ffmpeg 重新压制
- 换实拍片段：改 build_video.py 里的 FOOT（起点秒数）后重跑
