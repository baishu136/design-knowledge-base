# overview

入口 src/index.tsx 维护位置分组、可见窗口与焦点。每条 Toast 负责测量、剩余计时、指针和退出。样式读取 data 属性与 CSS 变量。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`src/index.tsx:605` — `Toaster`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L605)
- [`src/index.tsx:64` — `Toast`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L64)
- [`src/index.tsx:22` — `Toaster defaults`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L22)
- [`src/index.tsx:148` — `Toast.offset`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L148)
- [`src/styles.css:96` — `styled toast`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L96)
- [`src/styles.css:298` — `collapsed transform`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L298)
- [`src/styles.css:468` — `light`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L468)
- [`src/styles.css:490` — `dark`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L490)
- [`src/styles.css:708` — `reduced`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L708)
- [`src/styles.css:430` — `mobile`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L430)
- [`src/styles.css:150` — `icon`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/styles.css#L150)
- [`src/index.tsx:610` — `hotkey`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L610)
