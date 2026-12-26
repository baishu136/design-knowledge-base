# 覆盖范围与后续任务

状态：首轮核心系统完成建档；不是全量细读完成。全仓词法候选扫描共1727条命中，非test/fixture/stories命中1717条；同一动画可有多个命中，import也可能命中，禁止把这两个数当动画数量。

| 优先级 | 任务 | 验收条件 |
|---|---|---|
| P1 | 高阶可视化与引导流程 | 二期建档 Dashboard 3D 透视活跃度天际线（activitySkyline3d.js）、WebGL 年度粒子回顾（recap/engine.js）与 Onboarding 首次引导 8 组关键帧 |
| P1 | 跨平台材质与帧率实测 | 在 macOS 26+ Liquid Glass / macOS 15 Vibrancy 与 Windows 11 高 DPI 下实测 Notch 10px 模糊展开、DockBackdrop 1 帧同步及 numeric-glyph-roll blur 合成层成本 |
| P2 | 补充交互与伴生子工程 | 继续建档热力图 0.32 径向聚光灯、helpPopover、垂直拖拽排序与 trayComposer；分域评估 native/macos WidgetKit、内置插件与 Ink TUI |
| P2 | 依赖与许可边界复核 | 独立核查外部下载 tokscale 与 koffi 许可；严禁将官网 site/ 的 React Bits Side Rays（MIT + Commons Clause v1.0）混入桌面 MIT 资产 |

检索[候选清单](references/animation-discovery.json)，按path与categories去重后挑选。每增加一个条目必须真实阅读实现、绑定固定Commit、补sources和许可证；发现不存在某类型不创建占位动画。当前未建立录屏/截图目录，因为没有真实运行素材。
