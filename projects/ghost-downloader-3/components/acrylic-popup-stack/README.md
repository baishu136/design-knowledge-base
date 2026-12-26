# PopupStack 桌面亚克力堆叠弹窗（9103）

`ghost-downloader-3.component.acrylic-popup-stack` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9103) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

在主窗隐藏于后台时以不抢焦的右下角亚克力卡片呈现下载完成通知、交互请求与独立任务进度。

## 结构

Popup 基类（无边框不获焦顶层窗 + 悬停显露头按钮）派生 NotificationPopup 与 TaskPopup（带 Win 独立 AppUserModelID 与任务栏进度），由 PopupStack 配合 DoNotDisturb 与 1s 限频音效统一排队。

## 参数

宽 364px、内距 16px、屏边距 12px、间距 8px、圆角 8px；通知默认 5s；最多同时 3 张任务卡；动效 333/167/250ms；Win11 Accent Acrylic "20202030"/"FFFFFF30"。

## 交互状态

悬停显示头按钮并暂停倒计时；水平右滑跟手（>width/3 关闭、>4px 回弹、<=4px 视作点击）；任务完成原地无缝替换为完成通知；勿扰态暂存待释放。

## 输入、输出与状态

PopupStack.add(popup, replacing=None)、close(id)；输出 clicked/dismissed/exited/layoutChanged。

## 反馈与生命周期

声明 WindowDoesNotAcceptFocus 绝不抢焦；长驻任务卡沉底、短时通知叠顶并在溢顶时优先淘汰旧短时通知；Win 读系统动画开关跳过动画。

## 框架无关迁移

Win11 非激活亚克力浮窗需在客户区铺 alpha=1 防鼠标穿透；长驻交互卡与瞬时通知须分优先级排队。

## 最小用法（说明性片段，未编译）

```
stack = PopupStack(dnd, sound.play); stack.add(NotificationPopup(item))
```

## 限制

macOS 与 Wayland/XWayland（系统限制客户端绝对定位，须降级原生通知）。

## 源码

- [`app/platform/desktop_notification.py:41` — `Popup.WIDTH`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L41)
- [`app/platform/desktop_notification.py:643` — `Popup swipe threshold`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L643)
- [`app/view/shell/task_popup.py:26` — `TaskPopup`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/shell/task_popup.py#L26)
- [`app/view/shell/notifier.py:21` — `MAX_SHOWN_TASK_POPUPS`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/shell/notifier.py#L21)
- [`app/platform/taskbar.py:90` — `addTaskbarButton`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/taskbar.py#L90)
