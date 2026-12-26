# materials

三端窗口原生材质策略完全独立，无自定义背景图功能：
- **Windows**：支持 `Mica`（Win11 默认）/ `MicaAlt` / `Acrylic`（`"00000030"`/`"FFFFFF30"`）/ `Aero` / `None`；Win10 拖动亚克力时借 `WM_ENTERSIZEMOVE`/`WM_EXITSIZEMOVE` 临时切换透明渐变避免拖动掉帧；Win11 弹出栈与托盘菜单启用未公开 `ACCENT_ENABLE_ACRYLICBLURBEHIND`（`"20202030"`/`"FFFFFF30"`）+ DWM 圆角，并铺 `alpha=1` 像素防点击穿透。
- **macOS**：通过 PyObjC 注入 `NSVisualEffectView`（`UnderWindowBackground` + `BehindWindow`）叠 48/255 调色层。
- **Linux**：实色窗口配自研双层高斯 CDF 8 切片外阴影（`layers = ((10.0, 5, 0.22), (5.0, 2, 0.12))`），经 Wayland `org_kde_kwin_shadow_manager` 与 X11 `_KDE_NET_WM_SHADOW` 交由合成器外绘。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/view/windows/main_window.py:622` — `MainWindow Win Acrylic`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L622)
- [`app/view/windows/main_window.py:689` — `MainWindow Mac NSVisualEffect`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L689)
- [`app/platform/shadow.py:94` — `KWin shadow layers`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/shadow.py#L94)
- [`app/platform/desktop_notification.py:565` — `Popup._applyAcrylic`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop_notification.py#L565)
- [`app/view/shell/tray.py:73` — `AcrylicMenu`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/shell/tray.py#L73)
- [`app/view/windows/main_window.py:79` — `DropOverlay color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/windows/main_window.py#L79)
- [`app/view/dialogs/task_draft.py:252` — `TaskDraftDialog mask color`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_draft.py#L252)
- [`app/view/pages/task_page.py:88` — `TaskCommandBarView shadow`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/pages/task_page.py#L88)
