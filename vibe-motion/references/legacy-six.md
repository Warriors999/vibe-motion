---
name: vibe-motion
description: 用 Vibe Motion 设计、编码、渲染与评审 MG 动效、动态海报、品牌片头和代码动画。可只输出分镜或提示词，也可交付带原创声音的 MP4 和源码。适用于用户点名 vibe motion 或希望对比几种动态风格的任务。
metadata:
  version: "2.0.0"
---

<!-- codex-skill-reread:v1 -->
**Step 0 - Mandatory re-read.** For each new user task, including another task in the same session or a task resumed after compaction, re-read the live `~/.codex/AGENTS.md` and this complete `SKILL.md` before substantive work. Re-read any selected workflow file before following it. A prior read, summary, or skill description does not satisfy this step. Follow the current user's request and higher-priority instructions when they conflict.


# 旧版 2.0 六项练习（命令从技能根目录执行）

先区分需要提示词、可跑样例、定制成片还是评审。保留用户给定内容、画幅、声音、时长和编辑边界。只问提示词就交付可直接执行的完整一段。要求作品时继续渲染和检查。

## 从题材选动作

读对应风格全文及同名 assets/*.js。用户指定风格优先。自由创意先找到主题中独有的动作或材质，写出一个能在静音状态看懂的视觉变化。比较两种不同变化，给出推荐和首帧、高潮、收尾。已有明确方案可直接执行。不自动套用办公场景。

| 主动作 | 导演稿与验收 |
|---|---|
| 按拍拼装、机械秩序 | [bauhaus](bauhaus.md) |
| 等高线变形、色带流动 | [liquid](liquid.md) |
| 纸张错版、剪贴定格 | [collage](collage.md) |
| 光学折射、玻璃遮挡 | [glass](glass.md) |
| 低分辨率、横向卷轴 | [pixel](pixel.md) |
| 三维扫描、目标锁定 | [hud](hud.md) |

其余题材查 [原手册](handbook.md) 第 02、06 节的 16 个美术方向、S01–08 及场景例子。S06 对应 bauhaus。未配样片的方向，按最相近导演稿的深度重新写出动作规则与声音。第 03 节的弹簧、错峰和缓动仅供选择，风格的机械、阶梯或连续运动优先。复刻样例允许直接运行；定制要按新主题重画主角和动作，不能仅换字调色。

## 制作与交付

在新工作目录复制本技能的 assets 和 scripts。Python 3.10+ 隔离环境安装 playwright numpy imageio-ffmpeg，使用 Chrome 或 python -m playwright install chromium。示例从副本根目录运行：

    python scripts/render.py bauhaus test.jpg --still 249 --width 960
    python scripts/render.py bauhaus film.mp4

--mute 去音，默认横屏 1920×1080。输出路径必须空闲。assets/stage.js 提供 Canvas 基本图形，scene(t) 按秒采样。scripts/render.py 的 sound 生成配乐。改变时长同步修改 300 帧、480000 采样数、淡出与镜头节点。换竖版重新布局并改画布与缩放，禁止直接拉伸。可另选适合任务的引擎。

先渲染最复杂的定帧，再检查前后运动。成片至少对照导演稿逐项复看起势、动作峰值、定格，核实文件可解码、时长、声道、文字安全区及冲突。静音看动作，再听声音是否对齐。未试听如实说明。若改掉颜色便认不出该风格，先重写运动。记录问题所在秒数和修订结果。交付成片、可修改源码及复现命令，区分实测和推断。
