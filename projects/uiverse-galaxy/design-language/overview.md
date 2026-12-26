# overview

Uiverse Galaxy 是社区开源的纯声明式 UI 片段归档库，全仓共 3,804 个文件（3,802 份 `.html` 片段分布在 11 个目录 + `README.md` 与 `LICENSE`），覆盖 927 位社区作者，零 `<script>`。按形态分为纯 HTML+`<style>`（3,369 份，88.6%）与 Tailwind CSS（433 份，11.4%）。

| 目录 | 文件数 | 纯 CSS | Tailwind | 含 `@keyframes` |
|---|---:|---:|---:|---:|
| `Buttons` | 1,231 | 1,082 | 149 | 284 |
| `Cards` | 726 | 602 | 124 | 184 |
| `loaders` | 718 | 697 | 21 | 694 |
| `Toggle-switches` | 260 | 241 | 19 | 37 |
| `Inputs` | 226 | 190 | 36 | 27 |
| `Forms` | 180 | 129 | 51 | 16 |
| `Checkboxes` | 171 | 157 | 14 | 46 |
| `Patterns` | 103 | 103 | 0 | 3 |
| `Radio-buttons` | 102 | 96 | 6 | 27 |
| `Tooltips` | 62 | 49 | 13 | 15 |
| `Notifications` | 23 | 23 | 0 | 23 |

**分析**：Galaxy 不是单一应用的设计系统，也不存在全库统一 Token 或主题架构。正确用法是将其作为“纯 CSS 状态机、材质与微交互模式词典”，抽取交互机制与缓动结构，隔离样式命名空间并接入宿主色彩与无障碍规范，绝不将单个社区作品的色值或尺寸冒充全库规范。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`README.md:5` — `Galaxy overview`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/README.md#L5)
- [`README.md:22` — `Licensing and Attribution`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/README.md#L22)
- [`LICENSE:3` — `MIT License`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/LICENSE#L3)
- [`Buttons/adamgiebl_purple-wasp-14.html:3` — `Tailwind gradient border button`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Buttons/adamgiebl_purple-wasp-14.html#L3)
- [`Patterns/csemszepp_nasty-snake-68.html:21` — `repeating-conic-gradient pattern`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Patterns/csemszepp_nasty-snake-68.html#L21)
- [`Notifications/alexruix_gentle-octopus-87.html:20` — `multi-stage notification keyframes`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Notifications/alexruix_gentle-octopus-87.html#L20)
