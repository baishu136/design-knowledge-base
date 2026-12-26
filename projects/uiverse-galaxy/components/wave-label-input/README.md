# 波浪浮动标签输入框（7103）

`uiverse-galaxy.component.wave-label-input` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7103) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

聚焦或有值时通过逐字波浪上浮标签与中心展开下划线强化输入引导（来源 Inputs/AbanoubMagdy1_afraid-yak-99.html，作者 AbanoubMagdy1）。

## 结构

.wave-group 内顺序放置 <input required>、下划线承载 <span class="bar"> 与 <label>，标签将每个字符拆分为带内联 --index 的 <span class="label-char">。

## 参数

宽 200px、输入字号 16px、底线 1px solid #515151；初始标签 18px #999，激活态 translateY(-20px) 14px #5264AE；字符错峰 calc(var(--index)*0.05s)，过渡 0.2s ease；高亮条高 2px 双向各扩 50%。

## 交互状态

静止空值；聚焦（字符波浪上浮 + 底线双向展开）；失焦有值 :valid（底线收回，标签常驻顶部）。缺失 :invalid、:disabled 与焦点环。

## 输入、输出与状态

原生 <input> 值与表单事件；通过 HTML 内联 CSS 变量 --index 传入字符序号。

## 反馈与生命周期

:focus 与 :valid 借通用兄弟选择器 ~ 驱动下划线与字符；失焦后若为空则字符按原延迟回落。

## 框架无关迁移

非必填字段改用 placeholder=" " + :not(:placeholder-shown)；给拆分字符加 aria-hidden="true" 并另配 sr-only 完整 label 防止读屏逐字拼读；改用 transform scale 替代 font-size/width 动画消除重排，顶部预留 20px 空间。

## 最小用法（说明性片段，未编译）

```
<div class="wave-group"><input id="f1" placeholder=" " class="input"><span class="bar"></span><label for="f1" class="label"><span class="sr-only">Name</span><span aria-hidden="true" class="label-char" style="--index:0">N</span>...</label></div>
```

## 限制

超过 12 字符的长标签（累计延迟过长）、需要常驻 placeholder 格式示例的日期/编号字段。

## 源码

- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:5` — `.wave-group HTML --index`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L5)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:23` — `.wave-group .input`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L23)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:44` — `.wave-group .label-char`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L44)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:49` — `.wave-group floating label active`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L49)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:66` — `.wave-group .bar:before/.bar:after`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L66)
- [`Inputs/AbanoubMagdy1_afraid-yak-99.html:80` — `.wave-group underline focus expand`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Inputs/AbanoubMagdy1_afraid-yak-99.html#L80)
