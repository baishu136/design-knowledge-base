# lilt 动画复核 · 2026-12-14

基线 [`3dbdc3fa3826`](https://github.com/chhongzh/lilt/tree/3dbdc3fa38260fbc0f96e63da114f181bd12f072) · 复核 dev [`18201d7f7afc`](https://github.com/chhongzh/lilt/tree/18201d7f7afc7e713a04abd423c9406fbe20911b)。GitHub 比较显示 dev 仅有 README 变化，代码哈希沿用 main。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [Control 延迟等待与结果换位（6611）](../animations/busy-result/README.md) | `3dbdc3fa3826` | 相同 | 忙碌延迟与结果保持分开。网络响应时间为模拟输入。 |
| [Chip 居中弹性下划线（6612）](../animations/chip-fill/README.md) | `3dbdc3fa3826` | 相同 | 填充进度使用 ChipSpring，Response 不作为结束时间。 |
| [Cursor 四边反色焦点（6613）](../animations/cursor-glide/README.md) | `3dbdc3fa3826` | 相同 | 保留前后缘各自时间常数。跨层附加位移见 6624。 |
| [Cursor 压缩、倾斜与跃迁（6614）](../animations/cursor-press/README.md) | `3dbdc3fa3826` | 相同 | 按下与回弹分开。压缩量叠加于焦点边框，不能当按钮整体缩放。 |
| [Dialog 上方落入（6615）](../animations/dialog-drop/README.md) | `3dbdc3fa3826` | 相同 | 检查弹出与返回目标位置，浏览器无法验证原生合成层。 |
| [Scroll 拖动、橡皮筋与外推（6616）](../animations/drag-fling/README.md) | `3dbdc3fa3826` | 相同 | 跟手阶段与释放后的回弹分开。触摸惯性需在设备复核。 |
| [Drawer 贴边滑入（6617）](../animations/drawer-slide/README.md) | `3dbdc3fa3826` | 相同 | 检查抽屉侧向进退。叠层焦点与上层消失边界仍需设备测试。 |
| [Button 长按裁切确认（6618）](../animations/hold-confirm/README.md) | `3dbdc3fa3826` | 相同 | 按住确认与提前释放分别验证，700 ms 为示例传入的阈值。 |
| [CheckBox 与 Radio 中心填充（6619）](../animations/mark-fill/README.md) | `3dbdc3fa3826` | 相同 | 勾选与填充共享进度，图标栅格化仅在浏览器观察。 |
| [Label 端点停留与弹性回读（6620）](../animations/marquee/README.md) | `3dbdc3fa3826` | 相同 | 起始等待和终端驻留分开，文本宽度由本地字体决定。 |
| [Push 页面视差与返回预移（6621）](../animations/page-stack/README.md) | `3dbdc3fa3826` | 相同 | 核对页面宽度三分之一的视差，跨层焦点冲量另见 6624。 |
| [Scroll 焦点距离错峰（6622）](../animations/scroll-wave/README.md) | `3dbdc3fa3826` | 相同 | 各行响应随距离变化。父子滚动值与设备像素取整仍需原生对比。 |
| [Toast 底部提示替换（6623）](../animations/toast-slide/README.md) | `3dbdc3fa3826` | 相同 | 停留时间与进出弹簧分开，超长文本换行待验证。 |
| [跨层焦点起跳与落地压缩（6624）](../animations/cursor-leap/README.md) | `3dbdc3fa3826` | 新增 | 焦点框随换层脉冲升起并略微变宽，落地后短暂压扁再回到目标框。 |
