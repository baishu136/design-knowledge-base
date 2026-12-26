# RangeSlider 双柄视频裁剪滑块（9106）

`ghost-downloader-3.component.range-trim-slider` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9106) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

音视频片段下载的时间区间裁剪，在 50px 紧凑高度内整合双柄粗拖、时间戳防碰撞气泡、行内精准输入与悬停帧预览。

## 结构

纯自绘 QWidget（总高 50px：24px 气泡 + 4px 间隙 + 22px 滑柄轨道）配懒创建的无边框 PreviewPopup（164×94px，内图 160×90px）。

## 参数

HANDLE_SIZE 22px、内芯半径 5px、轨道高 4px；气泡高 24px/字号 12px/圆角 4px；预览图 160×90px、距滑块上方 6px；气泡最小间距 2px。

## 交互状态

点击轨道自动吸附较近手柄，拖动夹紧 min<=start<=end<=max；两气泡间距 <2px 时以中点对称外推再夹紧边界；点击气泡原位弹 56×24 LineEdit；悬停按离散帧索引去重回调预览图。

## 输入、输出与状态

setRange(min, max)、setValues(start, end)、setPreviewProvider(fn)；发射 rangeChanged(start, end)。

## 反馈与生命周期

纯事件驱动零后台定时器；鼠标离开或隐藏立即关闭预览浮窗。

## 框架无关迁移

双标签防碰撞采用“中点对称外推 + 边界夹紧”两步法零迭代稳定解算；帧预览必须按离散索引去重防止高频解码。

## 最小用法（说明性片段，未编译）

```
slider = RangeSlider(formatter=toTime, parser=parseTime); slider.setRange(0, 300); slider.setPreviewProvider(frameAt)
```

## 限制

缺乏键盘微调与触屏大热区的无障碍高要求场景（需自行补键盘左右键与大命中区）。

## 源码

- [`app/view/components/range_slider.py:11` — `RangeSlider.HANDLE_SIZE`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/range_slider.py#L11)
- [`app/view/components/range_slider.py:22` — `PreviewPopup.PREVIEW_W`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/range_slider.py#L22)
- [`app/view/components/range_slider.py:264` — `RangeSlider._labelRects collision`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/range_slider.py#L264)
- [`app/view/components/range_slider.py:21` — `RangeSlider.LABEL_FONT_SIZE`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/range_slider.py#L21)
