# 从拖动到停稳，分页器该用哪一种

以下为跨项目选型分析。三个项目处理的是分页过程中的不同环节。

| 需求 | 源码入口 | 输入和输出 | 风险与取舍 |
|---|---|---|---|
| 拖完后平滑吸附 | [Embla 轨道（4701）](../../projects/embla-carousel/animations/snap-seek/README.md) | 根据目标、当前位置和速度推进整条轨道 | 快速反向时保留当前速度与位置。若宿主已负责惯性，避免叠加第二个求解器 |
| 自由拖到任意角度 | [FSPagerView 共边翻页（3802）](../../projects/fs-pager-view/animations/cube-turn/README.md) | 读取连续位置，给每张卡计算角度和支点 | 角度可倒读。不同尺寸或额外间距会破坏共边条件，必须核实投影 |
| 把章节进度放在前景 | [Paper Onboarding 页点（7702）](../../projects/paper-onboarding/animations/page-focus/README.md) | 选中变化同步改变点径与轨道位置 | 过快连点要检查旧目标清理。页点很多时可改用 [只读指示器（3302）](../../projects/fs-pager-view/components/page-indicator/README.md) 配合数值文本 |

## 用同一半程测试区分效果

在 [图册（3301）](https://baishu136.github.io/design-knowledge-base/previews/#3301) 按「停在半程」，保持位置切换样式。两张主卡的 p 分别为 −0.5 与 +0.5。以下数值按 FSPagerView 默认参数计算。

- [封面（3801）](../../projects/fs-pager-view/animations/cover-flow/README.md) 两侧角度约 ±47.73°，局部深度同为 −0.25 个步长。宜用来观察邻项方向。
- [轮盘（3803）](../../projects/fs-pager-view/animations/wheel-orbit/README.md) 两卡透明度均为 0.6，反向轮盘只改变弧线朝向。阴影裁切与层叠须单独检查。
- [重叠与线性（3804）](../../projects/fs-pager-view/animations/stack-spacing/README.md) 两卡均缩放为 0.825。切换时比较中心间距从 0.61 倍卡宽到 0.87 倍卡宽的变化。
- [缩出（3805）](../../projects/fs-pager-view/animations/zoom-out/README.md) 此时缩放已停在 0.85。将进度调回离整数页 0.1 页处，可见缩放恢复为 0.9。
- [深度（3806）](../../projects/fs-pager-view/animations/depth-reveal/README.md) 只有后页缩至 0.75。[淡换（3807）](../../projects/fs-pager-view/animations/cross-fade/README.md) 两页均保持全尺寸，普通透明叠加时检查底色透出。

## 迁移验收

建议只让一个模块写入连续位置。把几何计算作为纯函数，把目标页和已停稳页分开保存。用慢拖、半途反向、缩放窗口和减少动态四种情况检查状态。键盘切换也要能到达末页。网页按钮缓动来自本库示例，不能据此确定 UIKit 减速时间。
