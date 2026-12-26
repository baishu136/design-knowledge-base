# Hold to Confirm 长按确认（8103）

`ui-moments.component.hold-confirm` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#8103) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

删除等破坏性操作的防误触按住确认按钮，结合短按礼貌提示、后半微颤预警与收缩对勾。

## 结构

.hold-wrap 包含 <button class="hold" aria-describedby>（内叠 .hold-fill 进度层、.hold-label 图标文案、.hold-check 对勾 SVG）及 <p aria-live="polite"> 提示栏。

## 参数

胶囊 168×50px（圆角 25px），完成缩为 50×50px 正圆（.55s var(--spring)）；蓄力 1100ms，55%（605ms）后 ±0.6px/110ms 微颤；短按提示门槛 <240ms，停留 1400ms；演示复位 1800ms。

## 交互状态

待机、按住蓄力（data-holding，scale .965）、后半预警颤动、提前松手弹簧退回、已完成（data-done 反白正圆描勾 + aria-label="Deleted"）。

## 输入、输出与状态

支持鼠标/触摸按住及键盘按住 Space/Enter（忽略 event.repeat）；禁用 contextmenu 防长按弹出菜单；blur/visibilitychange 安全取消。

## 反馈与生命周期

提前松手读取实时 getComputedStyle(fill).scale 交由 springValue 弹回 0，无跳变；减少动态仍保持 1100ms 防误触门槛。

## 框架无关迁移

生产必须移除 1800ms 自动复位，改为对接真实异步提交回调并在不可逆删除后禁用按钮；高无障碍场景建议保留弹窗确认兜底。

## 最小用法（说明性片段，未编译）

```
<div class="hold-wrap"><button class="hold" type="button" aria-describedby="h-s"><span class="hold-fill"></span><span class="hold-label">Hold to delete</span><svg class="hold-check" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button><p id="h-s" aria-live="polite"></p></div>
```

## 限制

高频重复触发操作或无法维持长按的辅助输入唯一路径。

## 源码

- [`gallery/originals/index.html:203` — `hold-confirm CSS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L203)
- [`gallery/originals/index.html:415` — `hold-confirm HTML`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L415)
- [`gallery/originals/index.html:656` — `hold-confirm JS`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L656)
- [`gallery/originals/index.html:662` — `hold duration`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L662)
- [`gallery/originals/index.html:685` — `hold tremble`](https://github.com/guanmo-ai/ui-moments/blob/a82d4693aa965034e676f0abf3bd4fcbdac8243c/gallery/originals/index.html#L685)
