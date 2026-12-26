# 实现原理

通过为默认态、:hover 与 :active 分别覆写 transition，解耦三段手感：悬停走 250ms 过冲曲线（y2=1.5）制造轻弹预备；按下切 34ms（约 2 帧@60Hz）消除迟滞；松手走 600ms 无过冲缓出归位。.edge 静止，立体厚度由 .front 与 .shadow 反向 Y 位移差形成。

## 生命周期与快速触发

三层节点常驻，CSS Transition 在任意中间帧切换悬停/按压均从当前插值位置平滑折返。

## 框架无关行为

输入：指针 :hover 与 :active 状态切换（以及键盘按住激活态）。

状态从 `{"front_translate_y_px": -4, "shadow_translate_y_px": 2, "brightness_pct": 100}` 到 `{"hover_front_translate_y_px": -6, "hover_shadow_translate_y_px": 4, "hover_brightness_pct": 110, "active_front_translate_y_px": -2, "active_shadow_translate_y_px": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

button:focus:not(:focus-visible) 保留键盘轮廓且隐藏鼠标点击框；未含 prefers-reduced-motion，迁移须补减动降级。

## 性能（静态分析，无 FPS 或内存实测）

顶面与阴影仅过渡 transform 并声明 will-change: transform，合成友好；父按钮过渡 filter: brightness(110%) 在大批量实例时需关注升层开销。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Buttons/cssbuttons-io_evil-monkey-41.html:28` — `.shadow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L28)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:59` — `.front`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L59)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:72` — `button:hover .front`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L72)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:79` — `button:active .front`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L79)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:84` — `button:hover .shadow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L84)
- [`Buttons/cssbuttons-io_evil-monkey-41.html:91` — `button:active .shadow`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/cssbuttons-io_evil-monkey-41.html#L91)
