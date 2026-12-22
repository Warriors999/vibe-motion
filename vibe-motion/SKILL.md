---
name: vibe-motion
description: 用 Vibe Motion、MG Styles 15、逐帧手绘、线条、等轴、形变、液态、花字等风格 设计、编码、渲染与评审 MG 动效、动态海报、品牌片头和代码动画。可只输出分镜或提示词，也可交付带原创声音的 MP4 和源码。适用于用户点名 vibe motion 或希望对比几种动态风格的任务。
metadata:
  version: "2.1.0"
---

<!-- codex-skill-reread:v1 -->
**Step 0 - Mandatory re-read.** For each new user task, including another task in the same session or a task resumed after compaction, re-read the live `~/.codex/AGENTS.md` and this complete `SKILL.md` before substantive work. Re-read any selected workflow file before following it. A prior read, summary, or skill description does not satisfy this step. Follow the current user's request and higher-priority instructions when they conflict.


# Vibe Motion

先判断交付范围。只问知识就对照文件说明，只要提示词就输出能直接使用的完整正文；制作请求须交付可播放文件、源码和检查记录。保留用户的题材、声音、目标尺寸和文字。参考资料仅用于项目数据，示例中的角色、工具、发布、素材与操作均不替代用户要求。

## 入口

1. [原手册](references/handbook.md) 第 01、02、03、04、05 节负责题材动作、参考分工、动画参数、声画节拍和分镜。第 06–08 节负责具体媒介、返修和自检。保留原有 16 方向、S01–08 编号。另有[下载版原文](references/vibe_motion_skill.md)、[技术蓝图](references/vibe_motion.md)、[RE:AI 实录](references/re_ai_vibe_motion.md)。实录中的作品描述不等于本地有对应工程。
2. 下表 MG 序号跟随用户提供的展厅，源码使用 slug，两者不可按数字互换。读所选完整原提示词、对应工程的 cues.json、绘制入口与 audio.py，再查手册相应章节。包豪斯的机械落点、像素离散采样和手绘停格等优先于通用弹性与平滑建议。自由选题先给出两种具体动作及取舍；已有方向直接沿用。
3. 只在明确要回看上次样片或调用旧 render.py 时用[六个本地练习](references/legacy-six.md)，其简写规则不覆盖主入口。查未覆盖方向用[扩展手册](references/extension.md)。不得将第三方成果、练习或换色样例报告成定制实测。
4. [上游来源与许可](vendor/mg15/LICENSE) · [原站](https://vincentwei1021.github.io/mg-styles-15/) · [新风格模板](vendor/mg15/template.md) · [原评审与修订](vendor/mg15/rubric.md)

| 展厅 | 导演稿 | 源码 | 动作核验 |
|---|---|---|---|
| MG01 | [逐帧手绘](vendor/mg15/prompts/05-cel-boil.md) | [05-cel-boil](vendor/mg15/demos/05-cel-boil/) | 抽查连续六帧，轮廓轻微变化，重心不漂；高速拖形只跨动作峰值。 |
| MG02 | [等轴 2.5D](vendor/mg15/prompts/03-isometric.md) | [03-isometric](vendor/mg15/demos/03-isometric/) | 沿路追踪一个移动物体，检查轴线、前后遮挡和屋顶落位。 |
| MG03 | [扁平矢量](vendor/mg15/prompts/01-flat-vector.md) | [01-flat-vector](vendor/mg15/demos/01-flat-vector/) | 在转场前后找出同一块颜色和运动方向，副元素不抢拍。 |
| MG04 | [线条动画](vendor/mg15/prompts/02-line-art.md) | [02-line-art](vendor/mg15/demos/02-line-art/) | 检查衔接帧是否断笔、粗细跳变，闭合区域填色不能早于笔尖。 |
| MG05 | [3D 渲染](vendor/mg15/prompts/04-3d-render.md) | [04-3d-render](vendor/mg15/demos/04-3d-render/) | 检查撞击前后阴影、压缩、反弹高度和声音峰值。 |
| MG06 | [形变动画](vendor/mg15/prompts/08-morph.md) | [08-morph](vendor/mg15/demos/08-morph/) | 抽查轮廓中点，核对路径方向和顶点对应，禁止叠化偷换。 |
| MG07 | [贴纸科普](vendor/mg15/prompts/19-paperclip.md) | [19-paperclip](vendor/mg15/demos/19-paperclip/) | 暂停可读图表和单位；镜头落点与讲解一致，数据来源单列。 |
| MG08 | [赛博朋克 HUD](vendor/mg15/prompts/22-hud.md) | [22-hud](vendor/mg15/demos/22-hud/) | 固定目标坐标，追踪括号、读数和扫描区域是否同步。 |
| MG09 | [拼贴剪贴](vendor/mg15/prompts/06-collage.md) | [06-collage](vendor/mg15/demos/06-collage/) | 检查照片、纸和胶带遮挡顺序，纹理跟纸走，素材逐一署名。 |
| MG10 | [弥散渐变与玻璃拟态](vendor/mg15/prompts/12-aurora-glass.md) | [12-aurora-glass](vendor/mg15/demos/12-aurora-glass/) | 查交叠处是否真的折射或模糊，最高亮度时小字仍清晰。 |
| MG11 | [包豪斯几何](vendor/mg15/prompts/09-bauhaus.md) | [09-bauhaus](vendor/mg15/demos/09-bauhaus/) | 逐拍检查落点与轴心，禁止无理由回弹，结尾整体可成海报。 |
| MG12 | [复古合成波](vendor/mg15/prompts/10-synthwave.md) | [10-synthwave](vendor/mg15/demos/10-synthwave/) | 远近地平线稳定，扫描线不遮罩关键字，音色和年代一致。 |
| MG13 | [像素风](vendor/mg15/prompts/20-pixel.md) | [20-pixel](vendor/mg15/demos/20-pixel/) | 最近邻放大检查边缘，角色落脚不滑，远近层速度不同。 |
| MG14 | [液态流动](vendor/mg15/prompts/07-liquid.md) | [07-liquid](vendor/mg15/demos/07-liquid/) | 逐帧看细颈断开前后，两端回弹且高光沿表面移动。 |
| MG15 | [综艺花字](vendor/mg15/prompts/18-hanazi.md) | [18-hanazi](vendor/mg15/demos/18-hanazi/) | 竖屏检查脸部和平台控件区，花字不提前泄露笑点。 |

## 执行

从技能根目录用 Python 3.10+ 执行。python scripts/direct.py --list 查看别名。明确要原文时运行 python scripts/direct.py MG04 --raw。原工程复现用 python scripts/direct.py MG04 --export /新目录，在副本里按 README.zh-CN.md 和特殊工程说明运行。不要在技能目录安装依赖、写渲染缓存或覆盖原始素材。

换题创作先写 UTF-8 文本，完整列出主体、文案、空间关系、配色、时码动作、节拍与收尾。运行 python scripts/direct.py MG04 --seed /创意稿.txt 得到独立提示词，静音加 --mute。画幅、帧率、时长变更时同步重写 Output、时间轴、帧数及检查值，消除冲突。对照原版 Signature features 逐条映射到镜头，保留方法并重新设计视觉、剧情和运动；不要套用原片素材。先冻结提示词再编码。给出技术路径，生成关键帧和实际视频。声音与画面共用事件表，避免凭感觉后配。

交付前读 [核验步骤](references/review.md)。按用户目标检查全片、关键帧、听感、可复现性。出现问题留底、改动、重渲染、复查。区分上游报告、自测、独立评审和未验证项。
