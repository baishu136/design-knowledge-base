# overview

`gallery/originals/interaction.mjs` 统一收口全部指针、手势与异常恢复：
- **触摸方向仲裁**：水平拖动控件在触摸时等待位移 `>= 7px` 且 `x > y` 才捕获指针，纵向优先放行页面滚动。
- **速度采样与触觉**：`100ms` 滑动窗口加权衰减采样松手速度（最小步长 `.008s`）；触屏提交调用 `navigator.vibrate?.(10)`。
- **全链路中断恢复**：用 `AbortController` 统一监听 `pointerup`/`pointercancel`/`lostpointercapture`/`contextmenu`/`blur`/`pagehide`/`visibilitychange`，杜绝拖拽卡死；按压 45ms（`--press-ease`）、回弹 `--return-ease`；精细指针悬停 `.91`、激活 `.78`。
- **双闸门减动与节流**：所有脚本检查 `motionEnabled()`（`!reducedMotion.matches && galleryActive !== 'false'`）；深浅切换走 `startViewTransition`（0.32s）；画廊滚动速度 `> 0.8 px/ms` 自动暂挂卡片动效。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`gallery/originals/interaction.mjs:52` — `bindDrag`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L52)
- [`gallery/originals/interaction.mjs:106` — `horizontal 7px threshold`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L106)
- [`gallery/originals/interaction.mjs:111` — `100ms velocity window`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L111)
- [`gallery/originals/interaction.mjs:124` — `recovery listeners`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L124)
- [`gallery/originals/interaction.mjs:46` — `vibrateOnTouch`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L46)
- [`gallery/originals/interaction.css:12` — `--press-duration`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.css#L12)
- [`gallery/originals/interaction.css:10` — `--press-ease`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.css#L10)
- [`gallery/originals/interaction.css:11` — `--return-ease`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.css#L11)
- [`gallery/originals/interaction.css:17` — `focus-visible ring`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.css#L17)
- [`assets/site.css:47` — `reduced motion global`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L47)
- [`assets/site.css:105` — `theme view-transition`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.css#L105)
- [`assets/gallery.mjs:849` — `fast scroll pause`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/gallery.mjs#L849)
- [`assets/site.mjs:8` — `setupCategoryMarker`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/assets/site.mjs#L8)
