# 最终审计与验证

状态：passed。

- json_files_parsed：`107`
- indexed_resources：`174`
- cherry-studio_text_snapshot_files_checked：`9949`
- cherry-studio-app_text_snapshot_files_checked：`3703`
- droiddeck_text_snapshot_files_checked：`2112`
- mihon_text_snapshot_files_checked：`1188`
- smooth-option-switcher_text_snapshot_files_checked：`15`
- source_records_checked：`1145`
- unique_cited_source_files：`100`
- parameter_evidence_bindings：`51`
- example_harness：`{"result": "passed", "scope": "scroll controller cancellation, replacement, disposal, missing DOM, moving target and one-frame boundary; loader clock cap, reset, wrap and phase", "visual_runtime": false}`
- droiddeck_example_harness：`{"result": "passed", "scope": "DroidDeck adapted single-edge spring: convergence at multiple simulated timesteps, velocity retention, latest target, disabled motion, dt cap and scale, critical damping reference", "visual_runtime": false}`
- skill_behavior：`{"result": "passed", "tests_run": 11, "scope": "read-only discovery, filters, bounded output, provenance, inherited dark tokens, path precedence, portable config, path boundary, Web runtime limits and reconstruction labels"}`
- web_recorded_evidence：`{"browser": "156.0.8078.4", "mode": "saved capture, hashes verified; no browser rerun", "known_issue": "rapid switch hit testing", "example_round_trips": 10}`

## 审计边界

JSON可解析、声明Schema子集、ID唯一、关联ID、索引路径、Markdown链接、来源Commit/行范围/SHA256、全部支持文本文件快照哈希、Mihon干净工作树、组件/动画数量、参数证据绑定与未知值防猜测均被检查。源码参数证据记录于validation-results.json。

前四个应用未运行。Node 运行 3 个移植内核（scroll controller、loader clock、DroidDeck单边spring），模拟多刷新步长不是实际设备FPS测试。未进行原生编译、GPU 或 FPS 测量。对性能和设计意图的解释是静态分析，不是实测或官方承诺。

## 浏览器专项与已知失败

Smooth Option Switcher 两份参考页和独立示例经无头 Chromium 单独运行。本审计只核对留档哈希和观测值。上游快速往返断言三次有一次失败，收起期间存在点击旧标签的风险。[证据与复现](projects/smooth-option-switcher/references/browser-checks.md)。审计通过不代表该问题消失。其余原生和 React 视觉示例仍未运行。
