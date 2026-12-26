# 双面 3D 翻转卡片（7104）

`uiverse-galaxy.component.flip-3d-card` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7104) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在有限面积内承载正面摘要与背面详情双层内容（来源 Cards/joe-watson-sbf_little-goat-24.html，作者 joe-watson-sbf）。

## 结构

透视外框 .flip-card → 3D 旋转容器 .flip-card-inner（preserve-3d）→ 绝对重叠的 .flip-card-front 与预旋转 180° 的 .flip-card-back。

## 参数

原固定尺寸 190px×254px、perspective 1000px、圆角 1rem、1px coral 描边、投影 0 8px 14px rgba(0,0,0,.2)；翻转过渡 transform 0.8s；两面 backface-visibility: hidden。

## 交互状态

静止 0deg 显正面；悬停外框 180deg 显背面。缺失键盘触发、点击切换、背面焦点隔离与减动降级。

## 输入、输出与状态

纯展示悬停驱动；迁移后宜改为受控 data-flipped 布尔态并绑定按钮切换。

## 反馈与生命周期

悬停检测挂在静止外框 .flip-card 而非旋转中内层，避免侧转脱焦抖动；中途移出平滑反转向 0deg。

## 框架无关迁移

增加按钮点击/键盘翻转态以支持触屏和键盘；隐藏面设置 inert 防止 Tab 落入背面；解除 .title 全局类冲突和固定 px 尺寸；减动偏好下退化为透明度淡入淡出。

## 最小用法（说明性片段，未编译）

```
<div class="u-flip-card" data-flipped="false"><div class="u-flip-card-inner"><div class="u-flip-card-front">...</div><div class="u-flip-card-back" inert>...</div></div></div>
```

## 限制

内含滚动区/表单录入的卡片、需要直接划选复制对比的资料表。

## 源码

- [`Cards/joe-watson-sbf_little-goat-24.html:19` — `.flip-card`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L19)
- [`Cards/joe-watson-sbf_little-goat-24.html:36` — `.flip-card-inner`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L36)
- [`Cards/joe-watson-sbf_little-goat-24.html:39` — `.flip-card:hover .flip-card-inner`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L39)
- [`Cards/joe-watson-sbf_little-goat-24.html:51` — `.flip-card-front/.flip-card-back`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L51)
- [`Cards/joe-watson-sbf_little-goat-24.html:64` — `.flip-card-back`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L64)
