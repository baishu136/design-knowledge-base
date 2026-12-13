# smooth-option-switcher 动画复核 · 2026-12-14

基线 [`190a9fca0dca`](https://github.com/zhoulinhua0-star/smooth-option-switcher/tree/190a9fca0dcaed44767b723cfc2edb179d6dfdc8) · 复核 main [`190a9fca0dca`](https://github.com/zhoulinhua0-star/smooth-option-switcher/tree/190a9fca0dcaed44767b723cfc2edb179d6dfdc8)。复核提交与基线一致，直接核对原快照。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [月付与年付次滑块切换（5611）](../animations/billing-glide/README.md) | `190a9fca0dca` | 相同 | 内块按 48% 宽、2% 与 50% 两个端点插值，文字换色统一为 500 ms。 |
| [主滑块平移与 Free 文字变色（5612）](../animations/primary-glide/README.md) | `190a9fca0dca` | 相同 | 主轨从示例 360 ms 校至 500 ms，恢复上游贝塞尔曲线与 100 ms 文字轨。 |
| [计费子菜单原位展开与标题退场（5613）](../animations/submenu-expand/README.md) | `190a9fca0dca` | 相同 | 标题 300 ms 退场，圆点和间隙 500 ms 合拢。保留即时命中切换，防止快速重开误击。 |
