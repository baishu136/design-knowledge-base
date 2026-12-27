# auto-animate 动画复核 · 2026-12-27

基线 [`cdaef5660220`](https://github.com/formkit/auto-animate/tree/cdaef5660220f562770f84fec6733a13b97438e8) · 复核 master [`cdaef5660220`](https://github.com/formkit/auto-animate/tree/cdaef5660220f562770f84fec6733a13b97438e8)。按默认分支取浅克隆并运行 git fsck --full，固定 240 个 Git blob。未安装依赖或执行上游项目。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希与复核链接](motion-review.json)

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [重排位移与锚边修正（3701）](../animations/retain-position/README.md) | `cdaef5660220` | 相同 | 先提交新顺序，再让留存项从旧位置补到新位置。 |
| [先让位再显现（3702）](../animations/delayed-add/README.md) | `cdaef5660220` | 相同 | 新行先占位，旧行让开后才浮现。 |
| [原位退出与邻项补位（3703）](../animations/pinned-remove/README.md) | `cdaef5660220` | 相同 | 旧内容固定在原位置逐渐消失，后排同时上移。 |
