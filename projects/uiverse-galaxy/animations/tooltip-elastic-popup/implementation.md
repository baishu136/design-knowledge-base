# 实现原理

采用 easeInOutBack 曲线（y1=-0.55 反冲预备，y2=1.55 越界回弹），0.3s 内同步插值 top、transform 与 opacity；隐藏态 pointer-events:none 防遮挡。

## 生命周期与快速触发

CSS Transition 中途移出即刻反向回缩；若指针在气泡跨越间隙瞬间移入可能闪烁。

## 框架无关行为

输入：指针悬停 .tooltip-container:hover。

状态从 `{"top_pct": 100, "translate_y_pct": -10, "opacity": 0, "pointer_events": "none"}` 到 `{"top_pct": -100, "translate_y_pct": 0, "opacity": 1, "pointer_events": "auto"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

仅绑定 :hover，缺 role="tooltip"、aria-describedby、:focus-within 与减动降级；回拉过冲对晕动敏感者较强，减动下应切纯淡入。

## 性能（静态分析，无 FPS 或内存实测）

过渡 transition:all 与 top 布局属性逐帧触发重排，且越界曲线会使 opacity 被钳制；迁移应拆轨为纯 transform + 独立 ease opacity。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Tooltips/elijahgummer_slimy-bobcat-84.html:9` — `.tooltip-container`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L9)
- [`Tooltips/elijahgummer_slimy-bobcat-84.html:22` — `.tooltip initial transform`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L22)
- [`Tooltips/elijahgummer_slimy-bobcat-84.html:25` — `.tooltip transition`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L25)
- [`Tooltips/elijahgummer_slimy-bobcat-84.html:37` — `.tooltip-container:hover .tooltip`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L37)
