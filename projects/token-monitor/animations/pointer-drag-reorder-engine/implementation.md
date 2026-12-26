# 实现原理

在滚动容器内容空间内一次快照全部条目矩形与 grabOffset，避免展开行折叠或自动滚动导致光标偏移；非拖拽兄弟项以 transform 实时让位。

## 生命周期与快速触发

松手、Cancel 或 Esc 即刻提交或无损回滚到快照顺序。

## 框架无关行为

输入：切换排列模式（纵向/横向/折行网格），直接拖拽卡片重新排序或点击随机洗牌。

状态从 `{"order": "initial"}` 到 `{"order": "reordered"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

每项支持键盘方向键调序并实时播报新序号，减动模式下无过渡瞬移。

## 性能（静态分析，无 FPS 或内存实测）

快照仅在 drag start 读取一次布局，拖拽中纯 transform 零回流。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/renderer/rowDragController.js:15` — `DEFAULT_DRAG_THRESHOLD`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/rowDragController.js#L15)
