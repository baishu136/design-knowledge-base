# 安装按钮内嵌双相伸缩旋转环（9313）

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9313) · 独立 Web 演示录制，动图经过采样和停帧。

[![安装按钮内嵌双相伸缩旋转环（9313）](../../../../previews/ghost-downloader-3/9313.gif)](https://baishu136.github.io/design-knowledge-base/previews/#9313)

ID：`ghost-downloader-3.animation.install-button-spinner` · source-verified · 原项目未运行

按钮锁宽隐藏文字并切出 16px 进度环与 6px 停止方块；准备阶段播 2000ms 双相伸缩旋转弧（0°→180°→0°），进入确定进度原地无缝切换顺时针扇弧。

适用：就地安装/同步按钮的“等待→确定进度→可取消”闭环反馈。

不适用：宽不足 24px 的极窄图标按钮。

- [结构化规格](spec.json)
- [原理、状态机与迁移](implementation.md)
- [固定版本源码](source-reference.md)

参数为 null 的字段不可补成框架默认数值。未录制原生应用。

[版本复核与还原边界](../../references/motion-review.md) · 规格取自 `17b7576163af`。

[交互 HTML 演示](preview/demo.html) · [范围与验证](preview/example.json)
