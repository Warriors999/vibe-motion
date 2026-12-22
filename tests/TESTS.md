# Vibe Motion 2.1 本机验证

[打开工作台](../studio/index.html) · [15 片抽帧](rendered.jpg) · [换题终版](final/video.mp4)

[工程来源](https://github.com/Vincentwei1021/mg-styles-15/tree/0f1f5db5c0325a590bc4f0801b91ebc9cf5fe499) · [MIT](../vibe-motion/vendor/mg15/LICENSE) · [校验清单](../vibe-motion/references/upstream.json)

330 个上游文件含 15 套提示词、工程、渲染和声音工具、素材及评审规则。站点前端和视频不计入 330。原文提取、别名、静音约束与哈希检查通过。本机安装目录和项目技能目录比对一致。

## 换题实测

MG11 以[分镜](offbeat/seed.txt)和[导演稿](offbeat/prompt.txt)为起点，用原创几何字形、唱盘和反拍制作。首次静音改编残留声音要求，已修正生成脚本并对全部 15 项回归。

1. [初版](offbeat/video.mp4)与[独立初评](offbeat/independent-review.md)发现高潮焦点丢失、裁切及转场等问题。
2. [二版](revision/video.mp4)恢复唱盘、修正遮挡。[独立复评](revision/recheck.md)确认五项中四项解决，唱盘转 O 仍粘连。
3. [终版](final/video.mp4)用同心环缩放后平移，延迟首个 F，末字第 263 帧落位。[第 223–270 帧](final/transition.png)自查未见原粘连，未做第三次独立打分。FFmpeg 解码 300 帧，1920×1080、30 fps、10 秒、静音。Chrome 无头播放到尾报告 1 次掉帧。

在 tests/final 安装 playwright、Pillow、imageio-ffmpeg 并使用本机 Chrome。python render.py 会重写本目录视频，python verify.py 生成抽帧，python play.py 测播放。工作台由仓库根目录 python -B studio/build.py 生成数据，python tests/check_studio.py 核对。tests/preview.py 供本机在已生成声音的上游副本试渲染，参数为副本绝对路径和工程目录名，会覆盖对应 proofs 试片。

## 工作台来源和测试边界

MG03、07、13 原片已通过上游 Git 对象比对。其余原片下载超时。11 支网页试片使用 Chrome、半尺寸、12 fps、临时替代字体。MG05 Blender 试片取 0–237 帧每三帧一张，25% 尺寸、5 samples、8 fps，未做最终合成。全部 15 项另做四个时间点的本机工程测试，网页按 1.1、4.8、7.1、9.35 秒取样，Blender 为 26、115、170、224 帧。下图取自工作台播放文件约 1、5、7、9 秒。

![工作台抽帧](rendered.jpg)

工作台通过 Chrome 本地文件加载测试，逐项核对时长、原稿复制内容和 audio.py 切换。复制测试使用模拟剪贴板。检查 1280 和 390 px 页面宽度。15 个 MP4 通过 FFmpeg 音画解码。以下是各工程重新生成的 WAV，48 kHz 双声道。未逐支试听，AAC 编码后峰值可能变化。MG03 有低频占比警告，MG04、MG10 有 2–5 kHz 警告。正式使用前需试听。

```text
[mgaudio] 01-flat-vector/out/audio.wav: 10.000s LUFS -14.04 TP -2.38 dBTP  WARN: too much sub (<60 Hz = 54.05% of energy)
[mgaudio] 02-line-art/out/audio.wav: 10.000s LUFS -14.07 TP -1.25 dBTP  WARN: harsh 2-5 kHz (7.79% of energy)
[mgaudio] 03-isometric/out/audio.wav: 10.000s LUFS -14.07 TP -1.20 dBTP
[mgaudio] 04-3d-render/out/audio.wav: 10.000s LUFS -14.04 TP -1.17 dBTP
[mgaudio] 05-cel-boil/out/audio.wav: 10.000s LUFS -14.05 TP -1.73 dBTP
[mgaudio] 06-collage/out/audio.wav: 10.000s LUFS -14.06 TP -1.17 dBTP
[mgaudio] 07-liquid/out/audio.wav: 10.000s LUFS -14.06 TP -3.02 dBTP
[mgaudio] 08-morph/out/audio.wav: 10.000s LUFS -14.03 TP -2.67 dBTP
[mgaudio] 09-bauhaus/out/audio.wav: 10.000s LUFS -14.33 TP -1.98 dBTP
[mgaudio] 10-synthwave/out/audio.wav: 10.000s LUFS -14.07 TP -4.23 dBTP
[mgaudio] 12-aurora-glass/out/audio.wav: 10.000s LUFS -14.03 TP -1.83 dBTP  WARN: harsh 2-5 kHz (10.52% of energy)
[mgaudio] 18-hanazi/out/audio.wav: 10.000s LUFS -14.07 TP -1.74 dBTP
[mgaudio] 19-paperclip/out/audio.wav: 10.000s LUFS -14.04 TP -1.66 dBTP
[mgaudio] 20-pixel/out/audio.wav: 10.000s LUFS -14.02 TP -1.94 dBTP
[mgaudio] 22-hud/out/audio.wav: 10.000s LUFS -14.03 TP -1.71 dBTP
```
