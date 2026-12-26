# droiddeck 动画复核 · 2026-12-14

基线 [`f65e7a3d436b`](https://github.com/Droid-Deck/DroidDeck/tree/f65e7a3d436bee56f32626dc3536708d12e43162) · 复核 main [`bbb058a675f9`](https://github.com/Droid-Deck/DroidDeck/tree/bbb058a675f9b524969ab00c447fa83fe8f944ef)。新快照按 Git 树校验 4655 个文件，复核所引文件的 SHA-256，根许可文本与基线一致。 [版本 0.8.0085](https://github.com/Droid-Deck/DroidDeck/blob/bbb058a675f9b524969ab00c447fa83fe8f944ef/app/build.gradle)。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希和复核链接](motion-review.json) · [全部预览](../../../previews/droiddeck/README.md)。新增快照在排除测试、资源等路径后有 68 个新增或有变化的文本候选文件命中动效词，命中量不代表动画数量。

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [主按钮按压与高亮光晕（4611）](../animations/button-press/README.md) | `f65e7a3d436b` | 有变化 | 按下缩小与阴影分轨。手柄按键映射与真机触觉待验证。 |
| [标签选中背景的先后缘弹性（4612）](../animations/chip-glide/README.md) | `f65e7a3d436b` | 有变化 | 检查双边追赶和尾缘延迟。示例仅覆盖横向标签，不含跨行转向。 |
| [保留速度的焦点环追随（4613）](../animations/focus-glide/README.md) | `f65e7a3d436b` | 有变化 | 核对快速切换期间独立的两边延迟，浏览器焦点不能验证 Compose 焦点组。 |
| [量化更新的动态RGB主题（4614）](../animations/inner-gamer/README.md) | `f65e7a3d436b` | 有变化 | 改用 HSV 饱和度 0.9、亮度 1 的原始色相对。未叠加主题最终可读性修正。 |
| [按钮四边扩张到启动场景（4615）](../animations/launch-flood/README.md) | `f65e7a3d436b` | 有变化 | 延迟先截断再按动效比例取整，补齐中心缩放、正弦圆角、渐变合并和单次覆盖信号。 |
| [场景升降面板与内容错峰（4616）](../animations/lift-sheet/README.md) | `f65e7a3d436b` | 有变化 | 上拉和错峰分开核对。新版 LiftSheet 还修改了漂移时钟，当前示例未模拟图片纹理。 |
| [品牌形变旋转加载器（4617）](../animations/logo-throbber/README.md) | `f65e7a3d436b` | 有变化 | 保持分段相位，图形为独立弧线，不能替代品牌轮廓。 |
| [卡片至详情容器过渡（4618）](../animations/page-flood/README.md) | `f65e7a3d436b` | 有变化 | 新版目标分支内容淡入由 240 降至 220 ms，图块延迟由 140 降至 120 ms，淡出由 220 降至 200 ms。示例保留基线普通分支。 |
| [会话Activity上下交接（4619）](../animations/session-activity/README.md) | `f65e7a3d436b` | 有变化 | Android 会话切换仅做容器内位移对照，未执行跨进程窗口交接。 |
| [胶囊按钮延展为阶梯菜单（4620）](../animations/step-out/README.md) | `bbb058a675f9` | 新增 | 保留按钮顶边，侧边和底边拉出一块带内凹圆角的面板，选项逐行上移浮现。 |
| [34 枚分形冰晶与 46 片碎冰崩落（4621）](../animations/frost-freeze-thaw/README.md) | `bbb058a675f9` | 新增 | 冻结会话时卡片缩至 0.82× 并沿四边凝结生长出 34 枚分形雪花冰晶，同时叠加冷色滤镜矩阵；解冻时冰层碎裂为 46 片受重力与旋转驱动的三角冰渣崩落。 |
| [斜向封面墙波纹与 3D 弹跳硬币（4622）](../animations/empty-library-coin-ripple/README.md) | `bbb058a675f9` | 新增 | -13° 斜向无尽漂移封面墙上，一枚金属硬币飞入砸击屏幕产生 1250 ms 径向涟漪波纹；之后任意点击墙面均可再次激起水波与 3D 翻转硬币。 |
| [顶部幕帘面板与解耦弹性按钮（4623）](../animations/drop-sheet/README.md) | `bbb058a675f9` | 新增 | 从屏幕顶部拉下带 12 个错峰内容项的快捷控制幕帘，底部手柄按钮通过独立 ride 弹簧与幕帘脱钩微微上弹跟随。 |
| [胶囊坍缩与速度拉伸飞点交接（4624）](../animations/flight-dot-hop/README.md) | `bbb058a675f9` | 新增 | 点击源胶囊后先压扁坍缩为圆点，再沿上方拱起 80 px 的二次贝塞尔抛物线按速度切线方向拉伸飞行，半程回调唤醒目标槽位高亮。 |
