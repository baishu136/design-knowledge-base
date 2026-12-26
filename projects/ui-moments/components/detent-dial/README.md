# Detent Dial 刻度旋钮（8102）

`ui-moments.component.detent-dial` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8102) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

0–10 离散档位旋转滑块，结合档位吸力、越界橡皮筋与解析阻尼弹簧落位。

## 结构

140×140px .dial 内含 11 枚放射刻度 .dial-ticks、可聚焦 .dial-knob（88×88px + 4×14px 指针槽）与居中 <output class="dial-value">。

## 参数

范围 0–10，扫角 ±135°（27°/格）；中心死区 7% 宽；越界 rubberBand 限幅 22°；拖动档位跟随柔度 0.32；拖动态 scale .96（45ms），释放 130ms。

## 交互状态

静止、悬停（grab）、拖动（data-dragging，scale .96）、键盘聚焦（outline-offset 6px）、跨档瞬间（数字 ±7px 翻动 + 对应刻度纵弹 1.6 倍）。

## 输入、输出与状态

role="slider" + aria-valuemin/max/now；支持圆周指针拖拽及 Arrow/PageUp(±2)/Home/End，变更派发冒泡 change 事件。

## 反馈与生命周期

越过底部 90° 缺口自动锁定当前侧端点；释放后以解析阻尼弹簧吸合最近刻度，跨档触发触屏 10ms 震动。

## 框架无关迁移

大跨度范围需抽稀刻度并调步长；依赖 bindDrag/rubberBand/springValue 三个纯工具函数，零框架依赖。

## 最小用法（说明性片段，未编译）

```
<div class="dial"><div class="dial-ticks"></div><div class="dial-knob" role="slider" tabindex="0" aria-valuemin="0" aria-valuemax="10" aria-valuenow="4"></div><output class="dial-value">4</output></div>
```

## 限制

精确四位数输入、极矮工具栏或需同屏显示全部分档文字的场景。

## 源码

- [`gallery/originals/index.html:161` — `detent-dial CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L161)
- [`gallery/originals/index.html:401` — `detent-dial HTML`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L401)
- [`gallery/originals/index.html:559` — `detent-dial JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L559)
- [`gallery/originals/index.html:565` — `detent dial math`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L565)
- [`gallery/originals/interaction.mjs:52` — `bindDrag`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L52)
- [`gallery/originals/interaction.mjs:3` — `rubberBand`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L3)
- [`gallery/originals/interaction.mjs:11` — `springValue`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/interaction.mjs#L11)
