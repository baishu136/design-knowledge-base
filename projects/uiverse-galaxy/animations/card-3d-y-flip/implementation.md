# 实现原理

外框静止承接 hover 与 1000px 视距，内层开启 preserve-3d 旋转 rotateY(180deg)，两面设 backface-visibility:hidden 且背面预旋 180°，转正后文字不镜像。

## 生命周期与快速触发

因 hover 挂在外框，翻转中途移出指针直接从当前角度反转回 0deg，不发生边缘反复脱焦。

## 框架无关行为

输入：指针悬停静止外框 .flip-card:hover。

状态从 `{"rotate_y_deg": 0, "visible_face": "front"}` 到 `{"rotate_y_deg": 180, "visible_face": "back"}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

纯 :hover 无法键盘或触屏访问，大角度 3D 翻转对晕动敏感者不友好；迁移须增按钮触发、背面 inert 及减动淡入淡出替代。

## 性能（静态分析，无 FPS 或内存实测）

仅过渡 transform: rotateY()，合成友好；多卡同屏长期维持 preserve-3d 与大投影需留意显存占用。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`Cards/joe-watson-sbf_little-goat-24.html:19` — `.flip-card`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L19)
- [`Cards/joe-watson-sbf_little-goat-24.html:35` — `.flip-card-inner transition`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L35)
- [`Cards/joe-watson-sbf_little-goat-24.html:36` — `.flip-card-inner`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L36)
- [`Cards/joe-watson-sbf_little-goat-24.html:39` — `.flip-card:hover .flip-card-inner`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L39)
- [`Cards/joe-watson-sbf_little-goat-24.html:51` — `.flip-card-front/.flip-card-back`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L51)
- [`Cards/joe-watson-sbf_little-goat-24.html:64` — `.flip-card-back`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L64)
