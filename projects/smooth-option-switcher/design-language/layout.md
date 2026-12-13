# layout

## 组件树与点击区域

```text
body 居中（无障碍版外包 fieldset / legend）
├─ mode 单选组：Free、Premium
├─ version 单选组：Monthly、Annual
└─ 外轨
   ├─ 绝对定位内容 z=100
   │  ├─ Free 标签
   │  └─ 右半区
   │     ├─ Premium 原尺寸标签 z=200 → 1
   │     └─ 周期行 z=150
   │        ├─ 月付、点、年付
   │        └─ 绝对定位次滑块
   └─ 普通流主滑块
```

这是一页一个控件的参考。没有窗口导航、侧栏、浮层路由或方向断点。参考版 body 使用 100vh 最小高度，横向溢出被隐藏，395px 为声明宽度，flex 可能压缩。无障碍版取消遮蔽，fieldset 的宽度取 395px 与视口宽减 32px 的较小值，子轨占满。320px 视口实测为 288px。

**分析**　嵌入侧栏时视口可能远宽于容器，需增加父级约束。等分滑块要求单行，两列变成不等宽时必须重算各段几何。圆角外焦点环应在祖先裁切区内留空间。上游没有专门处理 RTL。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；见[浏览器验证记录](../references/browser-checks.md)。

- [`skills/smooth-option-switcher/references/example.html:14` — `mode + version`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L14)
- [`skills/smooth-option-switcher/references/example.html:19` — `visual wrapper`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/example.html#L19)
- [`skills/smooth-option-switcher/references/styles.css:19` — `.btn-wrapper {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L19)
- [`skills/smooth-option-switcher/references/styles.css:33` — `.main-content {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L33)
- [`skills/smooth-option-switcher/references/styles.css:64` — `.premium {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L64)
- [`skills/smooth-option-switcher/references/styles.css:77` — `.version-menu {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L77)
- [`skills/smooth-option-switcher/references/styles.css:114` — `.menu-slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L114)
- [`skills/smooth-option-switcher/references/styles.css:131` — `.slider {`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/styles.css#L131)
- [`skills/smooth-option-switcher/references/accessible.html:13` — `fieldset.switcher-field`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/accessible.html#L13)
- [`skills/smooth-option-switcher/references/production.css:9` — `width: min(`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.css#L9)
- [`skills/smooth-option-switcher/references/production.md:21` — `## Geometry and responsiveness`](https://github.com/zhoulinhua0-star/smooth-option-switcher/blob/190a9fca0dcaed44767b723cfc2edb179d6dfdc8/skills/smooth-option-switcher/references/production.md#L21)
