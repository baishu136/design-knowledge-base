# 方案与计费周期 · 无依赖中文示例

在支持 CSS Grid、:has() 和 :focus-visible 的现代浏览器打开 [switcher.html](switcher.html)。无需联网、构建或脚本。GitHub 文件页会显示源码，可在本地直接打开 HTML。

![本库独立实现的进阶版年付状态，Chromium 156 实测截图](annual.png)

## 试用

1. 点击「进阶版」下的小字区域，确认先进入付费方案。选择「年付」。
2. 返回「基础版」并立刻重新点击右半区。应保留年付。
3. 用 Tab 进入，方向键切换方案，Tab 进入周期组，Shift+Tab 返回。打开系统减少动态效果，检查即时切换和键盘轮廓。

## 实现差异

分类为 original-reimplementation。交互参考 [上游固定版本](https://github.com/zhoulinhua0-star/smooth-option-switcher/tree/190a9fca0dcaed44767b723cfc2edb179d6dfdc8)，[许可与视频署名](../../../LICENSE-NOTES.md)单独记录。

本例以 Grid 同格叠放、嵌套 label 和 :has() 驱动两个伪元素。主轨 transform 和内轨 left 使用 500 ms 的 cubic-bezier(.34,.96,.6,.99)，分隔点和间隙随菜单一起收拢。标题在 300 ms 内隐去，基础版文字在 100 ms 内换色。外框上限 395 × 52 px，窄屏按容器缩小。上游[次滑块](../../billing-glide/spec.json)修改 left，[标题与预览](../../submenu-expand/spec.json)通过层叠变化交接。为避免过渡中还可点击旧周期，本例让 pointer-events 立即跟随方案，收起时隐藏次组 input。原生 checked 保留记忆。

示例只演示选择状态。接入表单时，plan 为 basic 应忽略 cycle。一个 form 内多个实例需要独立组名。由应用主动收起时需处理焦点恢复。长文本、读屏与强制颜色仍需宿主验证。

[主滑块规格](../spec.json) · [测试条件和实测范围](../../../references/browser-checks.md) · [机器可读元数据](example.json)
