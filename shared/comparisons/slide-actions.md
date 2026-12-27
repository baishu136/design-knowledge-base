# 相同侧滑进度下，操作栏如何排布

在[交互页（8201）](https://baishu136.github.io/design-knowledge-base/previews/#8201)点「半程」，切换四种模式。按钮的位置、宽度和遮挡各不相同。示例只模拟本地反馈。

## 可核算的半程样例

下表根据 [flutter-slidable](../../projects/flutter-slidable/README.md) 的非删除面板源码推导。假设 LTR 行宽 360，右侧面板占 180，三项等权。向左拖动 90，即露出半个面板。以面板左界为 0，露出窗口是 [90,180]。表内为裁切前的逻辑像素，行宽和按钮数量是演算输入。

| 模式 | 三个左边界 | 每项宽 | 半程可见情况 |
|---|---|---|---|
| [固定（8701）](../../projects/flutter-slidable/animations/behind-reveal/README.md) | 0、60、120 | 60 | 第二项后半和第三项 |
| [伸展（8702）](../../projects/flutter-slidable/animations/stretch-reveal/README.md) | 90、120、150 | 30 | 三项一起变窄 |
| [整组（8703）](../../projects/flutter-slidable/animations/scroll-reveal/README.md) | 90、150、210 | 60 | 第一项和第二项前半 |
| [抽屉（8704）](../../projects/flutter-slidable/animations/drawer-reveal/README.md) | 90、120、150 | 60 | 保留原宽度，后绘制的项覆盖前项 |

### 选型与迁移

- **需要固定目标位置**时选 BehindMotion。**强调同时展示所有动作**时试 StretchMotion，但应检查文字溢出和逐帧布局开销。
- **保持图文尺寸**时先试 ScrollMotion。需要层次时再比较 DrawerMotion，尤其要核对重叠区域命中、非等权和反向布局。
- 在 Flutter 中，换算关系是面板进度 = 整行绝对位移比例 ÷ 面板比例。不要拿整行的 50% 当作面板展开一半。方向与阈值相等时的分支见[交互说明](../../projects/flutter-slidable/interactions/overview.md)。
- [Sonner（1702）](../../previews/sonner/README.md) 滑走后会移除通知。[UI Moments（8616）](../../previews/ui-moments/README.md) 关注滑动确认。此处只揭示可选操作，松手打开面板不代表执行操作。

浏览器验证脚本按四种模式分别读取三个 DOM 矩形，核对归一化后的边界和宽度，并测试操作后关闭。原库的 Flutter 渲染、手势竞争、RTL 和完整滑动删除仍需单独验证。
