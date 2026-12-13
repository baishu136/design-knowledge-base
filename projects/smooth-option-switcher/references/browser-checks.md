# 双层选择器浏览器验证

2026-12-13 在 Windows 使用 Playwright 1.62.1 和无头 Chromium 156.0.8078.4。本库用独立浏览器上下文加载[固定版本](https://github.com/zhoulinhua0-star/smooth-option-switcher/tree/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references)的本地文件。页面 JavaScript 关闭。自动化进程读取计算样式并暂停 CSS 过渡，采样时刻不代表实际显示帧。

## 先看容易漏掉的情形

从 Premium + Annual 开始，点击 Free，然后立即尝试重新选 Premium。上游[验证程序](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/scripts/verify.cjs#L103)每隔约 25ms 在左右半区中心交替点击，共 10 轮。我们原样执行三次，第一次在第 112 行失败，预期 Premium + Annual，实为 Premium + Monthly。后两次通过，包括 280、395、560px 的**手动轨宽**检查。上游自己的[历史记录](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/verification.md)另有环境与结果。

为隔离定时差异，本库在参考版另做一次固定位置实验。视口 900 × 440 CSS px，DPR 2，横坐标为外轨左边界加 75% 轨宽再减 25px，纵坐标为外轨中心。这与上游的点击坐标不同。

| 收起进度 | 标题 z-index | 该点目标 |
|---:|---:|---|
| 0ms | 1 | Monthly |
| 25ms | 45 | Monthly |
| 100ms | 140 | Monthly |
| 150ms | 175 | Premium |
| 300ms | 200 | Premium |

另从稳定年付状态开始收起，暂停在 25ms，等待画面更新后真实点击该点，结果为 **Free + Monthly**。周期层 z-index 为 150，标题层也在参与过渡。这个实验验证了旧目标在收起期间仍能响应。它说明了一种可能的连点失效机制，无法追溯第一次失败时每一帧实际落点。不得把 150ms 写成所有设备的交接阈值。未在无障碍版本上重复这个坐标实验。

## 正常路径

- 参考版初始 Free + Monthly。点击预览区进入 Premium，选择 Annual，等待收起结束再进入时保留 Annual。标题透明度和圆点宽度均达到 0。
- 无障碍版在 320px 视口实测轨宽 288px。Tab、左右方向键、Shift+Tab 可在主次组之间切换。检查了右侧父容器和 Annual 焦点轮廓。中途启用减少动态效果后，次滑块过渡时长为 0s，活动动画数为 0。
- 下表分别采自切换主方案与切换周期的两次独立操作。主位置取变换矩阵的水平分量，次位置取菜单局部坐标 left。

| 暂停时刻 | 主位移 px | 预览缩放 | 次 left px |
|---:|---:|---:|---:|
| 0ms | 0 | 0.600 | 3.92 |
| 100ms | 92.73 | 0.792 | 49.13 |
| 250ms | 169.08 | 0.950 | 86.34 |
| 490ms | 193.40 | 1.000（舍入） | 98.19 |

## 本库独立示例

[中文示例](../animations/primary-glide/examples/README.md)用状态直接控制点击权限。280、320、395、560px 视口下检查了页面横向溢出。560px 视口下检查了键盘、焦点、25ms 暂停重开、10 轮快速往返和减少动态效果，最终仍是进阶版年付。在 0、100、250、490 ms 暂停两份页面的 CSS 过渡，对比主轨位移、子菜单缩放与计费滑块位置。位置差须小于 1.2 CSS px，缩放差小于 0.002，详见 [原始记录](browser-probe.json)。这是抽样比较，未比较全帧像素。截图仅为本库独立示例的稳定状态。

## 重放范围

[结构化记录](browser-probe.json)含页面、样式、示例、测试脚本与截图哈希。[本库脚本](../../../tools/check-switcher.cjs)依赖已有 Node、Playwright 与 Chromium，使用 manifest 指向的外部快照。在知识库根目录执行 `node tools/check-switcher.cjs` 可重放本库实验。浏览器可通过 CHROME_BIN 指定。只有显式加 `--record` 才覆盖该记录与示例截图。上游脚本的三次执行属于独立观察，重放本库脚本不会启动第三方验证程序。

常规 validate.py 只核对已记录证据、哈希和规格。未做读屏、WebKit、Firefox、真实触屏、字体放大、强制颜色、RTL 或性能测量。
