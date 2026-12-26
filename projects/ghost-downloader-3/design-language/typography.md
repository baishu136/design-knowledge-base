# typography

启动时 `buildFontFamilies` 根据 `QLocale` 脚本（简中/繁中/港澳/日/韩）自动排布平台 CJK 回退链：Windows 以 `Segoe UI` + `Microsoft YaHei UI` 等为核心，并在 `Application` 初始化显式设置 `QFont.PreferNoHinting` 消除高 DPI 文本字距抖动；macOS 以系统字体 + `PingFang SC/TC/HK` 为主。

基础字号层级委托给 QFluentWidgets，项目显式覆盖的精确字号包括：详情抽屉主标题 `20px DemiBold`、卡片组标题 `15px DemiBold`、可复制正文 `14px`、详情表格 `13px`、区间滑块气泡与草稿报错 `12px`。超长文本由 `ElidedLabel`/`LabelElideFilter` 自动单行截断，仅实际截断时挂载 Tooltip；源码未声明 `tnum` 等宽数字特性。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/platform/desktop.py:15` — `buildFontFamilies`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop.py#L15)
- [`app/platform/desktop.py:43` — `Windows font chain`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/desktop.py#L43)
- [`app/platform/application.py:55` — `PreferNoHinting`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/platform/application.py#L55)
- [`app/view/dialogs/task_drawer.py:179` — `HeaderCard font 20px`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/dialogs/task_drawer.py#L179)
- [`app/view/components/table_view.py:268` — `TableItemDelegate font`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/table_view.py#L268)
- [`app/view/components/range_slider.py:21` — `RangeSlider.LABEL_FONT_SIZE`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/range_slider.py#L21)
