# 实现原理

通过 --size/--color/--period 契约与 3 枚 .leaf 在 preserve-3d 空间内用负延迟保持首帧即动态；预览经 Shadow DOM 挂载，由 shadowRoot.getAnimations() 精确 pause()/play() 实现离屏与滚动冻结不重置。

## 生命周期与快速触发

离屏卸载节点，暂停或快速滚动时冻结在当前帧，恢复无缝续播。

## 框架无关行为

输入：挂载自动循环，支持 Shadow DOM 精准暂停/续播与参数调节。

状态从 `{"keyframe_pct": "0%,15%,90%,100%", "rotate_z_deg": -38, "rotate_y_deg": 0}` 到 `{"peak_pct": 49, "rotate_z_deg": -52, "rotate_y_deg": -68, "settle_rotate_y_deg": 8}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

外层 role="status" aria-label="Loading"，内部图形 aria-hidden="true"，内置 prefers-reduced-motion 暂停动画。

## 性能（静态分析，无 FPS 或内存实测）

纯 CSS 3D transform 关键帧无 JS 每帧负担，尺寸紧凑且画廊自动节流离屏实例。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`gallery/loaders/originals.mjs:5` — `paper-fold definition`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/loaders/originals.mjs#L5)
- [`gallery/loaders/originals.mjs:11` — `paper-fold defaults`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/loaders/originals.mjs#L11)
- [`gallery/loaders/originals.mjs:32` — `paper-fold animation`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/loaders/originals.mjs#L32)
- [`gallery/loaders/preview.mjs:10` — `Shadow DOM play/pause`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/loaders/preview.mjs#L10)
- [`gallery/loaders/editor.mjs:17` — `parametric ranges`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/loaders/editor.mjs#L17)
- [`assets/site.mjs:144` — `showLoadingAccent`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.mjs#L144)
