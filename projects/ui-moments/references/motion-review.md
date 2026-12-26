# ui-moments 动画复核 · 2026-12-26

基线 [`a82d4693aa96`](https://github.com/guanmo-ai/ui-moments/tree/a82d4693aa965034e676f0abf3bd4fcbdac8243c) · 复核 main [`a82d4693aa96`](https://github.com/guanmo-ai/ui-moments/tree/a82d4693aa965034e676f0abf3bd4fcbdac8243c)。首次建档即以固定提交按 Git 树校验全部 148 个文件，精选观默原创 6 组件与 8 组动效。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [墨滴开关扩散与滑块挤压（8611）](../animations/ink-bleed-switch/README.md) | `a82d4693aa96` | 相同 | 保留 640/460 ms 圆形 clip-path 墨滴蔓延、3 粒扇形墨珠与 520 ms 滑块弹跳，剥离原站画廊外框与 Geist 字体。 |
| [刻度旋钮解析阻尼弹簧与吸合（8612）](../animations/detent-spring-dial/README.md) | `a82d4693aa96` | 相同 | 复现 ±135° / 27° 步进（10 档）、0.32 档位柔度、22° 橡皮筋与 exp(-15t)cos/sin(13t)（0.48 s）解析弹簧，补键盘操作。 |
| [长按蓄力填充、预警微颤与收缩对勾（8613）](../animations/hold-tremble-confirm/README.md) | `a82d4693aa96` | 相同 | 复现 1100 ms 蓄力、240 ms 短按提示、55% 起 ±0.6 px 微颤、解析弹簧回退与 168→50 px 收缩描勾，移除自动循环复位。 |
| [机械滚轮数字循环与长按加速（8614）](../animations/odometer-digit-roll/README.md) | `a82d4693aa96` | 相同 | 复现 11 格循环滚轮、420 ms 过冲滚动、420 ms 长按起跳 + 140→45 ms 加速与 300 ms 触边轻晃。 |
| [果冻方块二维橡皮筋与定向拉伸回弹（8615）](../animations/jelly-directional-stretch/README.md) | `a82d4693aa96` | 相同 | 复现定向拉伸（0.6× 正交压窄、上限 0.18）、18 px 二维橡皮筋与 exp(-15t)cos/sin(13t) 二维解析弹簧。 |
| [滑动确认末端磁吸与速度阈值判定（8616）](../animations/swipe-velocity-confirm/README.md) | `a82d4693aa96` | 相同 | 复现 12 px 平方根磁吸、88% 位移或 >32% 且 >450 px/s 速度双门槛与 0.4× 速度弹簧回弹。 |
| [点赞爆发四轨联动与无重叠滚数（8617）](../animations/like-burst-feedback/README.md) | `a82d4693aa96` | 相同 | 复现 520/240 ms 心形弹跳、冲击环、延迟 60 ms 的 8 粒奇偶半径火花（560 ms）与 380 ms 无重叠滚数。 |
| [纸张折叠 3D 透视折页加载器（8618）](../animations/paper-fold-loader/README.md) | `a82d4693aa96` | 相同 | 复现 2.4 s 三页负相位 3D 折纸循环（86 px、perspective 1.7×、-30 ms/-0.065/-0.13 延迟），补暂停与减动降级。 |
| [Tide Progress 潮汐液面进度（8619）](../animations/tide-progress/README.md) | `a82d4693aa96` | 相同 | 液面随进度升降并伴随物理晃动波浪，进度文字通过双色裁剪在液面内外实时反相显示。 |
| [Leaf Tabs 3D 翻页选项卡（8620）](../animations/leaf-tabs/README.md) | `a82d4693aa96` | 相同 | 切换 D/W/M 周期时指示叶片在 3D 透视下抬升 translateZ(14px) 并绕 Y 轴翻转，联动柱状数据错峰重排。 |
| [Pull Cord 阻尼拉绳开关（8621）](../animations/pull-cord/README.md) | `a82d4693aa96` | 相同 | 向下拖拽或点击灯绳触发物理开关灯，松手后绳结沿阻尼弹簧纵向回弹并伴随微摆。 |
| [Merge Drops 磁吸融球液滴（8622）](../animations/merge-drops/README.md) | `a82d4693aa96` | 相同 | 拖动小液滴靠近主液滴时通过 SVG Gooey 滤镜实时拉丝融合，拉远后橡皮筋拉断并回弹合并。 |
| [Elastic String 弹性拨动琴弦（8623）](../animations/elastic-string/README.md) | `a82d4693aa96` | 相同 | 拨动或点击拉扯 SVG 二次贝塞尔琴弦后，琴弦继承释放速度产生高频欠阻尼往复余震直至平静。 |
