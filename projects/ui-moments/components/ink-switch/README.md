# Ink Switch 墨滴开关（8101）

`ui-moments.component.ink-switch` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8101) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

强调触感与因果反馈的二元功能开关，支持单文件离线导出。

## 结构

<button role="switch" aria-checked> 内叠三层：.ink-fill（圆形裁剪扩散层）、.ink-splash（3 枚墨珠粒子）、.ink-knob（抬升滑块及其 ::after 泪滴墨芯）。

## 参数

轨道 84×46px（圆角 23px）；滑块 36×36px，位移 38px（.52s var(--spring)）；墨芯 12×12px；墨层 clip-path circle(0@23px ↔ 80px@61px)；3 粒 5×5px 墨珠角 -60°/0°/+60°。

## 交互状态

关闭（居左显墨芯）、悬停（4px 柔晕）、按下（45ms 透明度 .78）、开启（墨满轨道、滑块居右、墨芯缩为 0）、focus-visible 2px 轮廓。未设 disabled 态。

## 输入、输出与状态

点击或键盘 Space/Enter 切换 aria-checked，主动派发冒泡 change 事件。

## 反馈与生命周期

每次切换先 cancelMotions() 取消所有在途 WAAPI 再重建，高频连点即时打断；减动变更同步取消并走 CSS 瞬切。

## 框架无关迁移

绑定宿主受控布尔值并补充 disabled 样式；调整轨道宽度时同步换算 23/61px 圆心、80px 半径与 38px 位移。

## 最小用法（说明性片段，未编译）

```
<button class="ink" type="button" role="switch" aria-checked="false"><span class="ink-fill"></span><span class="ink-splash"><i></i><i></i><i></i></span><span class="ink-knob"></span></button>
```

## 限制

多选项切换、轨道内嵌长文案或高密度表格批量开关。

## 源码

- [`gallery/originals/index.html:122` — `ink-switch CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L122)
- [`gallery/originals/index.html:386` — `ink-switch HTML`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L386)
- [`gallery/originals/index.html:506` — `ink-switch JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L506)
- [`gallery/originals/index.html:145` — `ink-knob transition`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L145)
