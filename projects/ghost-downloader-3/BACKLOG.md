# 覆盖范围与后续任务

状态：首轮核心系统完成建档；不是全量细读完成。全仓词法候选扫描共226条命中，非test/fixture/stories命中226条；同一动画可有多个命中，import也可能命中，禁止把这两个数当动画数量。

| 优先级 | 任务 | 验收条件 |
|---|---|---|
| P1 | 三端桌面实机验证 | 在 Windows 11/10（Mica/Acrylic）、macOS（NSVisualEffectView）与 Linux KDE/Wayland 实测无边框阴影、不抢焦通知栈与高 DPI 缩放 |
| P1 | 外部 Fluent 依赖核对 | 针对 pyside6-fluent-widgets 1.11.3.6 软分叉独立核实 ExpandButton 箭头旋转、InfoBar 显隐与 MaskDialogBase 内部曲线，暂不填猜测值 |
| P2 | 更多桌面组件与插件 | 继续建档任务详情抽屉、多协议 FeaturePack 配置页（BitTorrent/Bilibili/GitHub）与托盘菜单交互 |
| P2 | Android 子工程独立建档 | 如需收录 android/ Compose Material 3 Expressive 与液态玻璃客户端，须单独建立子项或明确分域，不得与桌面 Qt Token 合并 |

检索[候选清单](references/animation-discovery.json)，按path与categories去重后挑选。每增加一个条目必须真实阅读实现、绑定固定Commit、补sources和许可证；发现不存在某类型不创建占位动画。当前未建立录屏/截图目录，因为没有真实运行素材。
