# 实现原理

任一轴超过 1px 后按较大分量锁轴。禁用方向的位移 d/(1.5+|d|/20)。计算 |实际位移|/按下至释放毫秒，方向检查优先。成功后关键帧从已有位移开始，透明度同步归零。

## 生命周期与快速触发

未达标时清空位移和锁轴，恢复普通过渡。退出成功触发删除与 onDismiss，延迟卸载。

## 框架无关行为

输入：松手且方向合法，距离 ≥45px 或平均速度 >0.11px/ms

状态从 `{"offset": "松手位移", "alpha": 1}` 到 `{"offset": "沿允许方向再走自身一个宽或高", "alpha": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：文本被选中时停止拖动。示例取消指针会复位。

## 无障碍

CSS 在 prefers-reduced-motion 下关闭过渡及动画，保留键盘操作。

## 性能（静态分析，无 FPS 或内存实测）

拖动期关闭 transition，更新 CSS 变量。避免在每个 move 读取全列表几何。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/index.tsx:336` — `Toast.onPointerUp`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L336)
- [`src/index.tsx:381` — `Toast.onPointerMove`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L381)
- [`src/styles.css:394` — `swipe-out-right`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L394)
- [`src/index.tsx:22` — `Toaster defaults`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L22)
- [`src/styles.css:708` — `reduced`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L708)
