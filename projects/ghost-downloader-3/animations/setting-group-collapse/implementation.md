# 实现原理

QPropertyAnimation(b"maximumHeight") 驱动 200ms OutCubic 过渡，展开完成回调释放为 QWIDGETSIZE_MAX 以便子项增删；箭头旋转完全委托给外部 ExpandButton，其时长曲线保持 null 不猜测。

## 生命周期与快速触发

快速反向先 stop() 并以当前实测 height() 为起点折返；目录锚点跳转传 animate=False 瞬时展开以精准计算滚动坐标。

## 框架无关行为

输入：点击分组标题/箭头、搜索自动展开或点击嵌套折叠卡。

状态从 `{"maximum_height_px": 0, "chevron_deg": 0}` 到 `{"maximum_height_px": "sizeHint().height() then 16777215", "chevron_deg": 180}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未检查系统减动偏好；提供 animate=False 编程跳过入口。

## 性能（静态分析，无 FPS 或内存实测）

每帧修改 maximumHeight 触发父垂直布局重排与滚动范围重算，卡片极多时需留意布局开销。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`app/view/components/setting_card_group.py:59` — `CollapsibleSettingCard expandAnim`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L59)
- [`app/view/components/setting_card_group.py:150` — `CollapsibleSettingCardGroup collapseAnim`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L150)
- [`app/view/components/setting_card_group.py:157` — `ExpandButton initial angle`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L157)
- [`app/view/components/setting_card_group.py:266` — `ExpandButton delegated toggle`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L266)
