# smooth-option-switcher

双层互斥选项与常驻滑块：方案切换时，右侧说明原位展开成计费周期。分析对象是 Agent Skill 随附的两份 Web 参考页。

分析版本：1.0.0 / main / `190a9fca0dcaed44767b723cfc2edb179d6dfdc8`。15 个文本源文件参与全仓候选扫描；79 条词法命中不等于 79 个动画。

## 阅读导航

[在线体验](https://baishu136.github.io/design-knowledge-base/previews/#smooth-option-switcher) · [本项目预览清单](../../previews/smooth-option-switcher/README.md) · [全部项目](../../previews/README.md)

1. [设计语言](design-language/overview.md) → [Token](design-language/tokens.json) → [布局](design-language/layout.md)
2. 按需选组件或动画，然后读取同目录 spec.json。
3. [架构](architecture/overview.md) · [交互](interactions/overview.md) · [许可证](LICENSE-NOTES.md)
4. [版本复核与还原边界](references/motion-review.md) · [覆盖范围与待办](BACKLOG.md) · [来源索引](references/source-map.json)

## 组件

- [方案分段选择器（5102）](components/plan-switcher/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5102) · [HTML 演示](animations/primary-glide/examples/switcher.html)
- [计费周期子选择器（5101）](components/billing-menu/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5101) · [HTML 演示](animations/primary-glide/examples/switcher.html)

## 动画

- [主滑块平移与 Free 文字变色（5612）](animations/primary-glide/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5612) · [HTML 演示](animations/primary-glide/examples/switcher.html)
- [计费子菜单原位展开与标题退场（5613）](animations/submenu-expand/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5613) · [HTML 演示](animations/primary-glide/examples/switcher.html)
- [月付与年付次滑块切换（5611）](animations/billing-glide/README.md) · [在线操作](https://baishu136.github.io/design-knowledge-base/previews/#5611) · [HTML 演示](animations/primary-glide/examples/switcher.html)

## 完成边界

[浏览器验证与已知问题](references/browser-checks.md) · [可直接打开的中文示例](animations/primary-glide/examples/switcher.html) · [示例说明与截图](animations/primary-glide/examples/README.md)

无头 Chromium 156 的两份静态参考页，覆盖选中、插值、键盘与减弱动态。快速往返出现误命中，详见运行记录。 1.0.0 来自插件清单。独立示例与上游页面分开验证。未安装上游 Skill，未核验原视频帧或其他浏览器。
