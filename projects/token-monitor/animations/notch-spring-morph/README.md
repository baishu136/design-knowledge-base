# 刘海四态解析弹簧展开与焦散渐显（9912）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9912) · 独立 Web 演示录制，动图经过采样和停帧。

[![刘海四态解析弹簧展开与焦散渐显（9912）](../../../../previews/token-monitor/9912.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9912)

ID：`token-monitor.animation.notch-spring-morph` · source-verified · 原项目未运行

macOS 刘海轮廓在静默、悬停微探头与展开面板间以闭式解析弹簧连续变形：展开带 0.62 欠阻尼微过冲（预留 12% 过冲画布），收起用临界阻尼 1.0 干脆落位；内容随同一弹簧进度从 10px 高斯模糊渐清晰浮现，7 日柱图按 40ms 错峰弹起。

适用：顶栏动态岛/胶囊展开面板与硬件贴合状态面板。

不适用：低配核显大面积频繁全屏变形或无顶部安全区的常规桌面窗口。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `3b2f86ce0143`。

[交互 HTML 演示](../../components/macos-notch-panel/examples/demo.html) · [范围与验证](../../components/macos-notch-panel/examples/example.json)
