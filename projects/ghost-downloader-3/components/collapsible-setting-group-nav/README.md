# CollapsibleSettingCardGroup 设置组与联动目录（9105）

`ghost-downloader-3.component.collapsible-setting-group-nav` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9105) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

组织系统与插件动态注入的海量设置项，支持手风琴折叠、悬停排序、跨组搜索穿透与左侧锚点目录联动。

## 结构

左侧 164px SettingGroupNav（项高 32px）+ 右侧 FastScrollArea 堆叠 CollapsibleSettingCardGroup；CardPaintFilter 吞掉子卡独立边框融入统一底色，LabelElideFilter 强截超长标题；首次打开由 LoadingPage 分帧构建。

## 参数

NAV_WIDTH 164px；折叠/展开 200ms OutCubic；展开后解锁 maximumHeight=16777215；常规底色深 rgba(255,255,255,13) / 浅 170；锚点偏移 +36px。

## 交互状态

展开/折叠并持久化；悬停显露 30×30 上移/下移按钮调整组序；搜索过滤自动展开命中组并隐藏空组；目录点击无动画速展并锁住高亮直到滚动到位。

## 输入、输出与状态

addSettingCard(card)、setCollapsed(bool, animate)、setSearchText(text)、SettingGroupNav.refresh()；发射 orderChanged。

## 反馈与生命周期

排序采用先 removeWidget 再 insertWidget 规避 PySide6 悬垂项 Bug；分帧构造彻底避免设置页首帧冻结。

## 框架无关迁移

区分程序跳转目标与用户手动滚动，防止目录高亮中途闪烁；嵌套子卡统一由容器绘制表面与 1px 分隔线减少视觉层级噪音。

## 最小用法（说明性片段，未编译）

```
group = CollapsibleSettingCardGroup("Network", "network"); group.addSettingCard(card); nav.refresh()
```

## 限制

移动端窄屏（应折为二级路由列表）或单组内含上百个高频变高子项的列表。

## 源码

- [`app/view/components/setting_card_group.py:150` — `CollapsibleSettingCardGroup collapseAnim`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L150)
- [`app/view/components/setting_card_group.py:333` — `SettingGroupNav.NAV_WIDTH`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L333)
- [`app/view/components/setting_card_group.py:59` — `CollapsibleSettingCard expandAnim`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/components/setting_card_group.py#L59)
- [`app/view/pages/setting_page.py:37` — `LoadingPage`](https://github.com/XiaoYouChR/Ghost-Downloader-3/blob/17b7576163af86ffad8d98210b7c6e95df344d3d/app/view/pages/setting_page.py#L37)
