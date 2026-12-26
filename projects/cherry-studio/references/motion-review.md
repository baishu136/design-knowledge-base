# cherry-studio 动画复核 · 2026-12-14

基线 [`c3263227592a`](https://github.com/CherryHQ/cherry-studio/tree/c3263227592ad14313da2b4153bf88502c466454) · 复核 main [`1fa4611dbb5a`](https://github.com/CherryHQ/cherry-studio/tree/1fa4611dbb5ad63a71de45b3086f9963d8ec29a0)。新快照按 Git 树校验 15592 个文件，复核所引文件的 SHA-256，根许可文本与基线一致。 [版本 2.2.8](https://github.com/CherryHQ/cherry-studio/blob/1fa4611dbb5ad63a71de45b3086f9963d8ec29a0/package.json)。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希和复核链接](motion-review.json) · [全部预览](../../../previews/cherry-studio/README.md)。新增快照在排除测试、资源等路径后有 189 个新增或有变化的文本候选文件命中动效词，命中量不代表动画数量。

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [输入框归位反馈（3611）](../animations/composer-dock/README.md) | `c3263227592a` | 有变化 | 对照动画与清理的不同时间点，独立页仅刻画归位轨道。 |
| [Dialog内容与遮罩（3612）](../animations/dialog/README.md) | `c3263227592a` | 有变化 | 核对遮罩先结束而内容继续入场。原生 HTML dialog 的焦点机制与 React 组件分开。 |
| [用量格子入场（3613）](../animations/heatmap-entry/README.md) | `c3263227592a` | 有变化 | 确认关键帧时间，未给全部色块补造错峰。格数与数据为样本。 |
| [资源栏宽度展开（3614）](../animations/resource-pane/README.md) | `c3263227592a` | 有变化 | 拖动即时更新，程序化宽度改变才使用动画。浏览器未包含完整应用布局。 |
| [方向感知选择浮层（3615）](../animations/selector-shell/README.md) | `c3263227592a` | 有变化 | 外层透明度与内层缩放分离，补齐四侧各半 rem 入场。定位避让与挂载池未模拟。 |
| [可取消的阅读定位滚动（3616）](../animations/smooth-scroll/README.md) | `c3263227592a` | 相同 | 保留逐帧目标与 50 帧时钟，不能推算为固定时长。 |
| [文字流光等待态（3617）](../animations/text-shimmer/README.md) | `c3263227592a` | 有变化 | 仅对文字施加裁切渐变，保留线性循环。字体与颜色由示例环境提供。 |
| [搜索框展开与延后交还入口（3618）](../animations/search-reveal/README.md) | `1fa4611dbb5a` | 新增 | 按钮隐去，容器横向伸展，输入区同时增宽和显现。收回到按钮大小后图标才淡入。 |
| [8 弹簧解析弧线 AI 指针（3619）](../animations/browser-cursor-spring/README.md) | `1fa4611dbb5a` | 新增 | 由 x/y/heading/stretch/scoot/rotation/visibility/progress 八枚解析阻尼弹簧驱动智能指针，沿三次弧线飞行并随速度拉伸朝向，抵达后模拟点击压弹。 |
| [马赛克色块骨架溶解显现（3620）](../animations/painting-skeleton-reveal/README.md) | `1fa4611dbb5a` | 新增 | 生图占位闪烁最多 256 格圆角骨架块；真实图片就绪后各格瞬时采样对应区域均色，闭合缝隙并在 600 ms 内随机错峰溶解显现完整实拍图。 |
