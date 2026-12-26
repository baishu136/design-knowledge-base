# 实现原理

利用 WAAPI 播放抽稀后的物理关键帧包络，通过负边距 `mask-image` 在不改变行盒高度的前提下柔化裁切进出字形；完整读数保留在视觉隐藏的 `.token-number-reading` 供读屏读取，动态字形层标 `aria-hidden="true"`。分析上，四通道独立阻尼周期让位移动画略带弹性回弹的同时，模糊与主体缩放按临界/高阻尼收敛避免晃眼。

## 生命周期与快速触发

`capture(el)` 读取在途字形当前计算态；周期连切每位最多保留 `retargetLayers = 2` 个退场层并舍弃透明度 `< 0.25` 残影，每个旧字形保留独立 `departedAt` 与 `exitDirection` 续跑。

## 框架无关行为

输入：Token 总量、费用、Edge Dock/Notch 读数或明细行数值变化，及周期切换（`period: true` / `whole: true`）。

状态从 `{"translate_y_em": "±0.59375 * ink", "scale": 0.3984375, "opacity": 0, "blur_em": "0.16 * ink"}` 到 `{"translate_y_em": 0, "scale": 1, "opacity": 1, "blur_em": 0, "restored_plain_text": true}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

接入 `reducedMotion()` 直接调用 `settle()` 瞬切终值；读屏始终读取完整 `.token-number-reading` 而非零散单字。

## 性能（静态分析，无 FPS 或内存实测）

批量读写与关键帧缓存大幅降低 CPU 开销；但主大数字的 `filter: blur(...)` 会分配临时光栅表面，低端 GPU 上高频连续跳动须实机核验（实时高频读数已通过 `beginDigitRoll` 剔除 blur）。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/electron/tokenNumberAnimation.js:21` — `glyphDuration`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L21)
- [`src/electron/tokenNumberAnimation.js:23` — `layoutDuration`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L23)
- [`src/electron/tokenNumberAnimation.js:24` — `easing`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L24)
- [`src/electron/tokenNumberAnimation.js:30` — `wave`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L30)
- [`src/electron/tokenNumberAnimation.js:31` — `periodPace`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L31)
- [`src/electron/tokenNumberAnimation.js:32` — `periodWave`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L32)
- [`src/electron/tokenNumberAnimation.js:36` — `retargetLayers`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L36)
- [`src/electron/tokenNumberAnimation.js:37` — `retargetFloor`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L37)
- [`src/electron/tokenNumberAnimation.js:137` — `position response`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L137)
- [`src/electron/tokenNumberAnimation.js:146` — `travel ink ratio`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/tokenNumberAnimation.js#L146)
- [`src/electron/renderer/rowNumberMotion.js:86` — `rowNumberMotion.animate`](https://github.com/Javis603/token-monitor/blob/3b2f86ce0143827fde93683bbb5ed8d81727efe7/src/electron/renderer/rowNumberMotion.js#L86)
