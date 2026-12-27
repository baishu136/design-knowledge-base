# 可展开通知栈（1201）

`sonner.component.toast-stack` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#1201) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

多条非阻塞反馈

## 结构

Toaster → 列表 → Toast → 内容与操作

## 参数

默认三层、356px、间隔 14px，4000ms 普通寿命。

## 交互状态

前景可操作，后层收起时隐藏内容。悬停或聚焦展开，按下锁轴。不可关闭时禁用滑走，无选中态。

## 输入、输出与状态

position、visibleToasts、gap、duration、swipeDirections。关闭回调 onDismiss，超时 onAutoClose。

## 反馈与生命周期

按真实内容高度堆叠，删除前冻结偏移，退出后移除。

## 框架无关迁移

按稳定 ID 保存高度和剩余时间。示例固定三条、无限时长、右下方向，提供键盘替代。

## 最小用法（说明性片段，未编译）

```
放置 <Toaster position="bottom-right" /> 后调用 toast("已保存")。
```

## 限制

强制确认、不可丢失的错误详情。

## 源码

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
- [`src/index.tsx:336` — `Toast.onPointerUp`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L336)
- [`src/index.tsx:381` — `Toast.onPointerMove`](https://github.com/emilkowalski/sonner/blob/0d32cb4cdab9bba16d373bd2b73450c1ae4a321b/src/index.tsx#L381)
