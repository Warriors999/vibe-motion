# Vibe Motion

## 2.1 · 15 种风格的原提示词、工程和本机验证

[下载包含示例的完整项目](https://github.com/Warriors999/vibe-motion/archive/refs/heads/main.zip) · [查看 OFF BEAT 成片](tests/final/video.mp4) · [查看制作源码](tests/final/film.js)

解压后用浏览器打开 `studio/index.html`。15 支本地视频包含 3 支作者原片和 12 支本机低帧率试渲染。试片与原片的字体、帧率或后期效果有差异。

<details>
<summary>展开查看全部 15 种风格的关键帧</summary>

![15 种风格的关键帧](tests/rendered.jpg)

</details>

打开[离线工作台](studio/index.html)选择风格，复制原提示词或查看对应源码。每支片注明来源。查看[测试记录](tests/TESTS.md)、[换题成片](tests/final/video.mp4)、[技能入口](vibe-motion/SKILL.md)。原作来自 [Vincentwei1021 / mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15)，保留 [MIT](vibe-motion/vendor/mg15/LICENSE) 和[素材许可说明](vibe-motion/vendor/mg15/README.zh-CN.md)。

例如「用 $vibe-motion 的 MG11，把黑胶唱片变成音乐节片名，做一条 10 秒静音片头，交付分镜、视频和源码」。只想看原文时可在仓库根目录运行 python vibe-motion/scripts/direct.py MG11 --raw。

## 2.0 · 六部原创声音与动态研究

下载项目后用浏览器打开 [本地展厅](gallery/index.html)，切换成片、复制导演稿、查看源码。独立安装包目录为 [vibe-motion](vibe-motion/SKILL.md)。安装后可说「用 $vibe-motion 做一条玻璃折射片头」。渲染示例与依赖见技能说明。本页下方保留第一版手册与静频练习。

![六种动态研究](gallery/contact.jpg)

**代码动效提示词手册 · A prompt handbook for code-driven motion graphics**

[中文手册](PROMPTS.md) · [English field guide](GUIDE.en.md) · [技术蓝图](vibe_motion.md) · [项目背景](BACKGROUND.zh.md) · [版本记录 / Changelog](CHANGELOG.md) · [Releases](https://github.com/Warriors999/vibe-motion/releases)

把一句创意写成可执行的分镜。选取 8 套商业风格中的一套，用 12 条动画法则描述动作，再把时间、画幅和验收要求交给代码助手。

Turn a creative idea into a frame-by-frame brief. Pick one of eight style presets, direct movement with the 12 animation principles and specify what the coding assistant should deliver.

## 演示 · Quiet Signal

复制以下任一版本给代码助手。两段分别用于中文和英文画面。
Copy either prompt into a coding assistant. Each version uses its own on-screen language.

> 为虚构降噪工具「静频」设计 8 秒无声片头。用 Remotion + SVG，1920×1080，60 fps。暖白底、黑字、红色游标。前 2.5 秒让杂乱波形铺满网格，显示「滤去杂音」。接下来 3 秒游标从左向右擦过，留下清晰波形，显示「听见细节」。最后 2.5 秒把波形收成红点，匹配切到「静频」。末尾静止 1.5 秒。交付源码和 MP4。

> Create an eight-second silent opener for Quiet Signal, a fictional noise filter. Use Remotion and SVG at 1920×1080, 60 fps. Set black type on warm white. For 2.5 seconds show a noisy waveform on a grid with “Filter the noise”. Over the next three seconds a red cursor wipes across the grid to reveal a clean waveform and “Hear the detail”. In the final 2.5 seconds collapse the wave to a red dot and match cut to “Quiet Signal”. Hold still for the last 1.5 seconds. Deliver source and MP4.

### 检查分镜 · Check the shot list

下载仓库后在根目录运行。只需 Python 3.8+，无需安装依赖。脚本输出分镜和阅读区间，检查时间连续性，不渲染视频。

Run from the repository root with Python 3.8+ and no dependencies. The script checks timing and prints reading windows. Video rendering is a separate step.

```sh
python3 demo.py
python3 demo.py 30
```

| 镜头 / Shot | 60 fps | 完整阅读 / Hold |
|---|---|---|
| 滤去杂音 / Filter the noise | [0, 150) | 1.5 s |
| 听见细节 / Hear the detail | [150, 330) | 2 s |
| 静频 / Quiet Signal | [330, 480) | 1.5 s |

区间含起点、不含终点。60 fps 共 480 帧，30 fps 共 240 帧。
Intervals exclude the end frame. Expect 480 frames at 60 fps or 240 at 30 fps.

## 搜索关键词 · Keywords

代码动效、动画提示词、动态排版、分镜脚本、动画十二法则、数据可视化、生成艺术、视频合成

Motion graphics, animation prompts, kinetic typography, storyboarding, creative coding, generative art, Remotion, SVG, Canvas, Three.js, FFmpeg.
