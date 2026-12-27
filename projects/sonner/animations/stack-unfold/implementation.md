# 实现原理

i 从 0 开始。底部堆叠沿负 Y 移动。注意 --scale 展开后 calc(-1 * i * 0.05 + 1) 的加法优先级。展开同时切换高度、内容透明度与偏移。分析：差异高度适合按前缀和定位。

## 生命周期与快速触发

移除时先记当前 offset，余下各项重排。快速反转交由 CSS 过渡从中间值续接。

## 框架无关行为

输入：悬停、聚焦或默认展开

状态从 `{"scale": "1−0.05i", "bottom_shift_px": "−14i", "height": "首条高度"}` 到 `{"scale": 1, "height": "自身高度", "offset": "前序高度之和 + i × gap"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

CSS 在 prefers-reduced-motion 下关闭过渡及动画，保留键盘操作。

## 性能（静态分析，无 FPS 或内存实测）

测量会强制布局，height 插值也有布局成本。可按位置缓存高度，内容真正改变时才更新。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/index.tsx:148` — `Toast.offset`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L148)
- [`src/styles.css:298` — `collapsed transform`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L298)
- [`src/index.tsx:64` — `Toast`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L64)
- [`src/index.tsx:605` — `Toaster`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L605)
- [`src/index.tsx:22` — `Toaster defaults`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L22)
- [`src/styles.css:96` — `styled toast`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L96)
- [`src/styles.css:708` — `reduced`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L708)
