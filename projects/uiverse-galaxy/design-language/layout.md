# layout

Galaxy 不包含页面级布局、导航或响应式断点，所有片段均默认居中渲染于四周留白充裕的单元素预览舞台。

集成进真实界面需警惕三大布局边界：
1. **溢出裁切**：Tooltip（`top: -100%`）、Checkbox 涟漪（`scale(20)` 约 5em 直径）与 3D 翻转卡片（`rotateY(180deg)` 在透视下探出盒边）在 `overflow: hidden` 滚动容器内会被截断。
2. **堆叠上下文失控**：67 份片段硬编码 `z-index: 999` 至 `99999`（如 `Siyu1017_giant-catfish-51.html`），另有负 `z-index` 依赖宿主建立 `isolation: isolate`。
3. **相对视口单位**：部分加载器依赖 `vmin`，嵌入窄卡或按钮内易比例失调。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`Tooltips/elijahgummer_slimy-bobcat-84.html:37` — `.tooltip-container:hover .tooltip`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/elijahgummer_slimy-bobcat-84.html#L37)
- [`Tooltips/Siyu1017_giant-catfish-51.html:46` — `pure transform tooltip + z-index 99999`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Tooltips/Siyu1017_giant-catfish-51.html#L46)
- [`Cards/joe-watson-sbf_little-goat-24.html:19` — `.flip-card`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Cards/joe-watson-sbf_little-goat-24.html#L19)
- [`Checkboxes/Shoh2008_perfect-mouse-3.html:125` — `@keyframes ripple-33`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Checkboxes/Shoh2008_perfect-mouse-3.html#L125)
- [`Patterns/csemszepp_nasty-snake-68.html:8` — `pattern tile unit`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Patterns/csemszepp_nasty-snake-68.html#L8)
