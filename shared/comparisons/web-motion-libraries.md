# Web 动效选型与迁移

以下是基于源码的分析与迁移建议。编号链接可直接打开独立示例。各项目的精确参数、署名、来源与验证边界见项目目录。

| 任务 | 首选与实现 | 适用边界和已有方案 |
|---|---|---|
| 多条通知争用同一角落 | [Sonner](../../projects/sonner/README.md) 按高度累加偏移，折叠时只露出后层边缘。先锁方向，再判断滑动距离或速度。[展开（1701）](../../previews/sonner/README.md) | 不等高正文要在字体加载后复测。桌面独立窗口、焦点与亚克力材质可看 [Ghost Downloader 3（9311）](../../previews/ghost-downloader-3/README.md)。 |
| 数据刷新跨过千位 | [Number Flow](../../projects/number-flow/README.md) 按位权配对，纵向滚字与横向重排并行。连续模式能表达低位绕回。[进位（2701）](../../previews/number-flow/README.md) | 多位同步滚动的字形层数随跨度增长。按钮步进参考 [UI Moments（8614）](../../previews/ui-moments/README.md)，物理滚轮参考 [Token Monitor（9911）](../../previews/token-monitor/README.md)。 |
| 行项目增删时保持阅读位置 | [AutoAnimate](../../projects/auto-animate/README.md) 观察直接子节点，存量行逆向补偿位移，新增延后出现，删除脱流淡出。[插入（3702）](../../previews/auto-animate/README.md) | 需要稳定 DOM 身份。若只是已知排序，参考 [Token Monitor（9914）](../../previews/token-monitor/README.md) 的局部 FLIP。先测虚拟列表是否复用节点。 |

## 在目标框架中验证

1. **通知**。固定三种高度，切换悬停与键盘焦点。分别测试快速短滑、反方向长滑、动画中撤回。业务队列与离场节点分开清理。
2. **数字**。先走 999 → 1,000，再走 1,000 → 1,100。比较连续开关下末两位和分隔符。把可朗读的最终值与视觉滚动层分开。
3. **列表**。连续置顶再删除首项。确认只剩一个可聚焦副本，剩余行无突然跳位。测量阶段集中读几何，再集中写变换，避免每帧强制布局。
4. 三类效果均应在减少动态模式下复测最终状态。原库的策略与示例补充措施以各自规格为准。以上性能判断未经过设备基准测试。
