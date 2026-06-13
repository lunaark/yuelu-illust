# 生图提示词模板（月鹿 3D 版）

每张图单独生成。根据正文内容替换 `{变量}`，不要把多张图拼在一起。
这个模板同时用于 A/B/C 三档：A/B 直接喂给生图，C 档把填好的模板原样给用户去别的网站生图。

```text
Generate one standalone 16:9 horizontal Chinese article illustration. 3D clay / Pixar render, soft matte texture, soft studio lighting.

Recurring IP character required (keep it 100% consistent):
A cream-white baby deer named 月鹿. 3D clay Pixar style, round soft body, head-to-body ratio 1:1.5, a pair of symmetrical bright orange crescent-shaped antlers, simple black dot eyes, tiny mouth, 3 small orange freckles on each cheek with subtle blush, moss-green crossbody satchel with a small orange crescent moon mark, dark brown small hooves, short round tail. 月鹿 must perform the core conceptual action, focused and a little earnest — NOT a decorative mascot standing aside.

Visual DNA:
Bright off-white / clean light background. Lots of empty white space. 3D clay scene with low-saturation props (light grey, wood, warm white). Sparse red / orange / blue handwritten Chinese annotations. Clean, warm, slightly whimsical. No gradients abuse, no heavy shadows, no paper texture, no dark/cluttered background, no commercial vector style, no PPT infographic look, no cute mascot poster, no children's illustration, no realistic UI, no plastic cheap 3D.

Theme:
{正文配图主题}

Structure type:
{结构类型：Workflow / 系统局部 / 前后对比 / 角色状态 / 概念隐喻 / 方法分层 / 地图路线 / 小漫画分镜}

Core idea:
{这张图要表达的核心意思}

Composition:
{具体画面：月鹿在哪里、正在做什么动作、主要低科技物件是什么、信息如何流动}

Suggested elements:
{元素1} / {元素2} / {元素3}

Chinese handwritten labels (every character must be 100% correct, no typos, no missing strokes):
{标注词1} / {标注词2} / {标注词3} / {可选标注词4}

Color use:
月鹿 keeps its own colors (cream body, orange antlers, moss-green satchel). Orange for main flow / path / arrows. Red only for key warnings / problems / results. Blue only for secondary notes or system state.

Constraints:
One image explains only one core structure. Main subject around 40%-60% of canvas, keep at least 35% blank space. At most 3-6 short handwritten Chinese labels. No title in the top-left corner. Do not write the structure type on the image. Not a formal diagram / slide / dense explainer. Invent a fresh visual metaphor for THIS article, do not copy known cases. Clear but not instructional, interesting but not childish, strange but clean and warm.
```

## 图像编辑提示（A/B 档可用）

去掉左上角标题：

```text
Edit the provided image. Remove only the handwritten title "{要删除的文字}" and its underline from the top-left corner. Fill that area with the same clean off-white background. Preserve everything else exactly: the 月鹿 character, labels, paths, style, composition, aspect ratio, quality. Do not add any new text or objects.
```

改某个错字（中文校字常用）：

```text
Edit the provided image. The Chinese label currently reads "{错的字}", it should be "{正确的字}". Fix only that character so it is written 100% correctly, keep its color, position, handwriting style and everything else in the image unchanged.
```

增强月鹿参与感：

```text
Regenerate this illustration with the same core meaning and simple layout, but make 月鹿 more central to the conceptual action. 月鹿 should be doing the strange work that explains the idea, not standing beside it. Keep it clean, warm, 3D clay, not a decorative mascot.
```
