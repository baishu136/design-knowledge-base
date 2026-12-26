# 六个项目的动画复核 · 2026-12-14

本轮检查已有 44 组动画的引用与演示，校准 13 组，新增 7 组。点击项目名查看每个编号的来源变化与还原边界。项目主页的版本列沿用原设计系统基线，新增条目各自锁定来源。2026-12-26 新收录的五个项目（[uiverse-galaxy](../../projects/uiverse-galaxy/references/motion-review.md)、[ui-moments](../../projects/ui-moments/references/motion-review.md)、[ghost-downloader-3](../../projects/ghost-downloader-3/references/motion-review.md)、[cyime](../../projects/cyime/references/motion-review.md)、[token-monitor](../../projects/token-monitor/references/motion-review.md)）各自在首轮建档即留存基线复核记录。

| 项目与逐项复核 | 基线提交 | 复核版本与提交 | 变动候选文件 | 本轮新增 |
|---|---|---|---:|---|
| [cherry-studio-app](../../projects/cherry-studio-app/references/motion-review.md) | e6d157d2ea60 | [0.7.1 · 905e795884ae](https://github.com/CherryHQ/cherry-studio-app/tree/905e795884ae816040b55c0031b11c92b4407d87) | 143 | [1617](https://baishu136.github.io/design-knowledge-base/previews/#1617)、[1618](https://baishu136.github.io/design-knowledge-base/previews/#1618)、[1619](https://baishu136.github.io/design-knowledge-base/previews/#1619)、[1620](https://baishu136.github.io/design-knowledge-base/previews/#1620) |
| [mihon](../../projects/mihon/references/motion-review.md) | 4823ba69ca65 | [0.21.3 · 2cf5477dd036](https://github.com/mihonapp/mihon/tree/2cf5477dd03632af1ba30b5a1a5da0dfaedb8637) | 36 | [2617](https://baishu136.github.io/design-knowledge-base/previews/#2617)、[2618](https://baishu136.github.io/design-knowledge-base/previews/#2618)、[2619](https://baishu136.github.io/design-knowledge-base/previews/#2619)、[2620](https://baishu136.github.io/design-knowledge-base/previews/#2620) |
| [cherry-studio](../../projects/cherry-studio/references/motion-review.md) | c3263227592a | [2.2.8 · 1fa4611dbb5a](https://github.com/CherryHQ/cherry-studio/tree/1fa4611dbb5ad63a71de45b3086f9963d8ec29a0) | 189 | [3618](https://baishu136.github.io/design-knowledge-base/previews/#3618)、[3619](https://baishu136.github.io/design-knowledge-base/previews/#3619)、[3620](https://baishu136.github.io/design-knowledge-base/previews/#3620) |
| [droiddeck](../../projects/droiddeck/references/motion-review.md) | f65e7a3d436b | [0.8.0085 · bbb058a675f9](https://github.com/Droid-Deck/DroidDeck/tree/bbb058a675f9b524969ab00c447fa83fe8f944ef) | 68 | [4620](https://baishu136.github.io/design-knowledge-base/previews/#4620)、[4621](https://baishu136.github.io/design-knowledge-base/previews/#4621)、[4622](https://baishu136.github.io/design-knowledge-base/previews/#4622)、[4623](https://baishu136.github.io/design-knowledge-base/previews/#4623)、[4624](https://baishu136.github.io/design-knowledge-base/previews/#4624) |
| [smooth-option-switcher](../../projects/smooth-option-switcher/references/motion-review.md) | 190a9fca0dca | [1.0.0 · 190a9fca0dca](https://github.com/zhoulinhua0-star/smooth-option-switcher/tree/190a9fca0dcaed44767b723cfc2edb179d6dfdc8) | 0 | 校准现有轨道 |
| [lilt](../../projects/lilt/references/motion-review.md) | 3dbdc3fa3826 | [dev · 18201d7f7afc](https://github.com/chhongzh/lilt/tree/18201d7f7afc7e713a04abd423c9406fbe20911b) | 0 | [6624](https://baishu136.github.io/design-knowledge-base/previews/#6624) |

对四个应用按新提交取快照，核对 28,130 个 Git 文件，再从有变化的源码中筛选候选。词法命中涉及依赖、引用和注释，436 个候选文件尚未逐个深读。Lilt 默认分支对 main 仅有 README 差异，Smooth Option Switcher 提交未变。

## 按需求选演示

| 要解决的问题 | 操作和观察点 | 移植边界 |
|---|---|---|
| 提交和取消怎样共存 | [预测返回（2617）](https://baishu136.github.io/design-knowledge-base/previews/#2617) 从两侧短拖、长拖或中途取消，注意先淡出再结束位移 | 生产实现按导航栈决定提交。浏览器用 32% 代替系统事件 |
| 一颗按钮如何变成菜单 | [阶梯菜单（4620）](https://baishu136.github.io/design-knowledge-base/previews/#4620) 展开后立刻按 Esc 再打开，观察凹角、行错峰和焦点 | 示例固定向左下展开，原生会根据剩余空间翻边 |
| 弹簧进度有什么不同 | [图标替换（1617）](https://baishu136.github.io/design-knowledge-base/previews/#1617) 看缩放越冲，[焦点跳跃（6624）](https://baishu136.github.io/design-knowledge-base/previews/#6624) 看落地反向压缩 | 一种用目标位置驱动，另一种叠加速度。都没有原生固定持续时间 |
| 异步数据到达时如何过渡 | [额度弧（1618）](https://baishu136.github.io/design-knowledge-base/previews/#1618) 隐藏数据再拖到零，[笔记换文（2618）](https://baishu136.github.io/design-knowledge-base/previews/#2618) 反复切换长短内容 | 前者复用同一圆周，后者需要重新测量文字 |
| 有输入值时如何关闭 | [搜索展开（3618）](https://baishu136.github.io/design-knowledge-base/previews/#3618) 输入文字再连按两次 Esc，观察回焦顺序 | 容器和内部字段分别插值，注意工具栏挤压 |

## 校准与验证边界

- Cherry 移动端 [1611](https://baishu136.github.io/design-knowledge-base/previews/#1611) 复现半档内的磁吸权重，允许对照两种提交策略。[1612](https://baishu136.github.io/design-knowledge-base/previews/#1612) 重建定向光带与闪点，Canvas 噪声和原生 Skia 的像素仍会不同。[1613](https://baishu136.github.io/design-knowledge-base/previews/#1613) 增加双指与放大后平移，[1616](https://baishu136.github.io/design-knowledge-base/previews/#1616) 修正阻尼解。
- Mihon [2614](https://baishu136.github.io/design-knowledge-base/previews/#2614) 将 100 ms 采样用于显隐通知，位置仍逐次更新。[2615](https://baishu136.github.io/design-knowledge-base/previews/#2615) 补齐左右章节条。旧版导航与新装饰器分开收录。
- Cherry 桌面 [3615](https://baishu136.github.io/design-knowledge-base/previews/#3615) 将透明度与四向偏移分层。DroidDeck [4614](https://baishu136.github.io/design-knowledge-base/previews/#4614) 修正原始色对，[4615](https://baishu136.github.io/design-knowledge-base/previews/#4615) 和 [4618](https://baishu136.github.io/design-knowledge-base/previews/#4618) 分别处理首次覆盖与显现阈值。
- Smooth Option Switcher [5611](https://baishu136.github.io/design-knowledge-base/previews/#5611) 至 [5613](https://baishu136.github.io/design-knowledge-base/previews/#5613) 校准 100、300、500 ms 轨道。见[原页与演示采样](../../projects/smooth-option-switcher/references/browser-checks.md)。点击归属仍即时切换，避免复制参考页快速重开时的误触。

[交互检查](../../preview-validation.json)和[动图记录](../../previews/recordings.json)只覆盖本库演示。录制有抽帧和停留，不能从 GIF 反推原作时长。原生设备、读屏、GPU 与高刷新率表现待验证。优先补测真实多指与系统返回、阶梯菜单自动翻边、卡片目标分支和整屏离屏合成。
