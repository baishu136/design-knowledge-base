# Radial Menu 扇形菜单（8106）

`ui-moments.component.radial-menu` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8106) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

浮动主按钮沿上方圆弧错峰展开 4 个快捷动作，并用原生 inert 隔离收起态子项。

## 结构

180×130px .radial 包含 .radial-items[inert]（4 个 40×40px 圆形图标按钮，--n:0..3）与底部 52×52px 主按钮 .radial-main[aria-expanded]。

## 参数

极坐标起始角 200°、步进 46.7°、半径 66px、纵向偏移 +20px；展开错峰 calc(var(--n)*45ms)，收起反向错峰 calc((3-var(--n))*30ms)；位移缩放 .45s var(--spring)、透明 .2s；主图标旋转 45deg（.4s）。

## 交互状态

收起（.radial-items 带 inert 阻断 Tab 与点击）；展开（自动聚焦首项）；点击子项或 Esc 收起并归还焦点给主按钮。

## 输入、输出与状态

aria-expanded 受控展开态，支持点击与键盘 Esc 收起。

## 反馈与生命周期

利用原生 HTMLElement.inert 在收起瞬间即阻断焦点落入过渡中的子按钮；未内置点击菜单外部自动关闭。

## 框架无关迁移

生产环境须补外部 pointerdown 关闭与屏幕边缘防裁切翻转；超过 5 项应换用常规下拉或命令菜单。

## 最小用法（说明性片段，未编译）

```
<div class="radial"><div class="radial-items" inert><button style="--n:0">…</button></div><button class="radial-main" aria-expanded="false">＋</button></div>
```

## 限制

长文字标签菜单、多级嵌套或紧贴视口边角的无保护区域。

## 源码

- [`gallery/originals/gestures.html:185` — `radial-menu CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L185)
- [`gallery/originals/gestures.html:311` — `radial-menu HTML`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L311)
- [`gallery/originals/gestures.html:640` — `radial-menu JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L640)
- [`gallery/originals/gestures.html:646` — `radial arc geometry`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/gestures.html#L646)
