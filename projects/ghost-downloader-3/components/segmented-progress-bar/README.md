# SegmentedProgressBar 多线程分段进度条（9102）

`ghost-downloader-3.component.segmented-progress-bar` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9102) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

可视化 HTTP Range 多线程各分块在文件字节空间上的实时下载区间与相邻融合进度。

## 结构

轻量纯自绘 QWidget，维护以分块起始字节 start 为键的 _fillProgress 字典、合并后连续区间 _spans 与 16ms 补间定时器。

## 参数

高 4px、全圆角 radius=height/2；16ms 刷新、FILL_EASING 0.25、收敛阈值 1 字节；运行用 themeColor()、暂停琥珀、错误珊瑚红、透明无背景轨。

## 交互状态

运行态、暂停态（pause）、错误态（setError）；首次采样直落目标防闪烁，动态新拆分分块从各自 start 平滑生长，相邻/重叠区间自动合并消缝。

## 输入、输出与状态

鸭子类型兼容标准 ProgressBar：setValue(value)、pause()、setError(bool)。

## 反馈与生命周期

全部分块收敛（target - shown <= 1）自动停表，静态/暂停零 CPU 开销。

## 框架无关迁移

按分块起始偏移而非数组下标索引动画状态，保证动态窃取分块时不跳变；先合并重叠区间再绘圆角胶囊。

## 最小用法（说明性片段，未编译）

```
bar = SegmentedProgressBar(httpStep, card); bar.setValue(progress)
```

## 限制

未知总大小的流式下载或超大文件极细分片未设最小可视像素下限的场景。

## 源码

- [`features/http_pack/cards.py:14` — `SegmentedProgressBar.FILL_EASING`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L14)
- [`features/http_pack/cards.py:26` — `SegmentedProgressBar timer`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L26)
- [`features/http_pack/cards.py:64` — `SegmentedProgressBar paused color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L64)
- [`features/http_pack/cards.py:134` — `HttpTaskCard._createProgressBar`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/features/http_pack/cards.py#L134)
