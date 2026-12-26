# Ghost Downloader 3 · 原生 PyQt6 交互动效工作台

本目录提供与 Web 浏览器演示并行的 **本机原生 PyQt6 交互程序**（[qt_motion_studio.py](qt_motion_studio.py)），用于弥补 HTML/CSS 沙盒无法真实还原的桌面无边框顶层窗口（`FramelessWindowHint | WindowStaysOnTopHint | Tool | WindowDoesNotAcceptFocus`）、桌面级右滑手势关闭与原生 Qt `QPainter / QPropertyAnimation / QVariantAnimation` 渲染行为。

## 覆盖范围（6 组原生桌面动效）

| 代号 | 标签参数 (`--tab`) | 复现机制 |
|---|---|---|
| `9311` | `popup-slide-stack` | 真系统右下角无边框顶层浮窗队列：333 ms 滑入、167 ms 滑出、250 ms 重排、长驻沉底、右滑 `> width/3` 关闭 |
| `9312` | `segmented-progress-easing` | 16 ms `QTimer` + `FILL_EASING=0.25` 指数趋近、相邻重叠区间自动融合与线程窃取拆分 |
| `9313` | `install-button-spinner` | 2000 ms `QVariantAnimation` 双相伸缩圆弧（`450*t / 180*t` 与 `450+630*(t-1) / 180*(2-t)`）+ 6 px 停止块 |
| `9314` | `setting-group-collapse` | `QPropertyAnimation(maximumHeight)` 200 ms `OutCubic` 分组折叠展开 |
| `9315` | `editable-label-underline` | `QVariantAnimation` 150 ms `OutCubic` + `QPainter` 基线 `+2 px` 下划线滑展与主干选区编辑 |
| `9316` | `progress-toast-fill` | 6 px 圆角裁切、3 px 底部进度线（16 ms / 0.25 系数、0.5% 收敛阈值）与三态语义色 |

## 本地运行方式

需要本机已安装 Python 3 与 `PyQt6`（无需下载上游源码或安装 `pyside6-fluent-widgets`）：

```powershell
# 启动完整桌面工作台
python design-knowledge-base/projects/ghost-downloader-3/native-demos/qt_motion_studio.py

# 启动并直达指定动画页（如真桌面通知栈）
python design-knowledge-base/projects/ghost-downloader-3/native-demos/qt_motion_studio.py --tab popup-slide-stack

# 无头离屏自检（不弹窗，验证全部 6 组组件实例化与 QPixmap 渲染）
$env:QT_QPA_PLATFORM="offscreen"; python design-knowledge-base/projects/ghost-downloader-3/native-demos/qt_motion_studio.py --self-test
```

## 许可与验证边界

- **实现分类**：`original-reimplementation`（独立依据固定提交 `17b7576163af` 规格重写，详见 [../LICENSE-NOTES.md](../LICENSE-NOTES.md)）。
- **验证说明**：离屏自检证明本独立 Qt6 工作台可在本地 PyQt6 运行时正常初始化、切换状态与渲染；它**不改变**上游原应用 `Ghost-Downloader-3` 的 `runtime_verified=false` 标记。
