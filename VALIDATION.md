# 最终审计与验证

状态：passed。

- json_files_parsed：`581`
- indexed_resources：`862`
- shouzhuo_skill_files：`35`
- auto-animate_reviewed_animations：`3`
- auto-animate_text_snapshot_files_checked：`168`
- cherry-studio_reviewed_animations：`10`
- cherry-studio_text_snapshot_files_checked：`9949`
- cherry-studio-app_reviewed_animations：`10`
- cherry-studio-app_text_snapshot_files_checked：`3703`
- cyime_reviewed_animations：`9`
- cyime_text_snapshot_files_checked：`2808`
- driver-js_reviewed_animations：`2`
- driver-js_text_snapshot_files_checked：`202`
- droiddeck_reviewed_animations：`14`
- droiddeck_text_snapshot_files_checked：`2112`
- embla-carousel_reviewed_animations：`2`
- embla-carousel_text_snapshot_files_checked：`2730`
- fluid-slider-android_reviewed_animations：`2`
- fluid-slider-android_text_snapshot_files_checked：`30`
- flutter-slidable_reviewed_animations：`4`
- flutter-slidable_text_snapshot_files_checked：`60`
- fs-pager-view_reviewed_animations：`7`
- fs-pager-view_text_snapshot_files_checked：`39`
- ghost-downloader-3_reviewed_animations：`6`
- ghost-downloader-3_text_snapshot_files_checked：`759`
- lilt_reviewed_animations：`14`
- lilt_text_snapshot_files_checked：`126`
- mihon_reviewed_animations：`10`
- mihon_text_snapshot_files_checked：`1188`
- number-flow_reviewed_animations：`2`
- number-flow_text_snapshot_files_checked：`231`
- panzoom_reviewed_animations：`2`
- panzoom_text_snapshot_files_checked：`44`
- paper-onboarding_reviewed_animations：`3`
- paper-onboarding_text_snapshot_files_checked：`26`
- rough-notation_reviewed_animations：`3`
- rough-notation_text_snapshot_files_checked：`6`
- smooth-option-switcher_reviewed_animations：`3`
- smooth-option-switcher_text_snapshot_files_checked：`15`
- sonner_reviewed_animations：`2`
- sonner_text_snapshot_files_checked：`18`
- token-monitor_reviewed_animations：`12`
- token-monitor_text_snapshot_files_checked：`1987`
- ui-moments_reviewed_animations：`13`
- ui-moments_text_snapshot_files_checked：`122`
- uiverse-galaxy_reviewed_animations：`23`
- uiverse-galaxy_text_snapshot_files_checked：`3803`
- source_records_checked：`2113`
- unique_cited_source_files：`436`
- parameter_evidence_bindings：`504`
- example_harness：`{"result": "passed", "scope": "scroll controller cancellation, replacement, disposal, missing DOM, moving target and one-frame boundary; loader clock cap, reset, wrap and phase", "visual_runtime": false}`
- droiddeck_example_harness：`{"result": "passed", "scope": "DroidDeck adapted single-edge spring: convergence at multiple simulated timesteps, velocity retention, latest target, disabled motion, dt cap and scale, critical damping reference", "visual_runtime": false}`
- skill_behavior：`{"result": "passed", "tests_run": 14, "scope": "read-only discovery, filters, bounded output, provenance, inherited dark tokens, path precedence, portable config, path boundary, Web runtime limits, Lilt sources, numeric aliases, HTML entry paths and reconstruction labels"}`
- web_recorded_evidence：`{"browser": "156.0.8078.4", "mode": "saved capture, hashes verified; no browser rerun", "known_issue": "rapid switch hit testing", "example_round_trips": 10}`
- numbered_previews：`{"projects": 22, "animated_gifs": 156, "pages_routes": {"mode": "Offline Playwright route fixture for GitHub Pages project subpath", "codes": 236, "interactions": ["4615", "6613", "6612"], "mode_routes": ["8701", "8702", "8703", "8704", "3801", "3802", "3803", "3804", "3805", "3806", "3807"]}, "codes": 236, "unique_html_files": 158, "dedicated_animation_pages": 79, "scope": "local index, paths, aliases, SHA-256 and recorded Chromium interaction checks"}`
- html_demos：`{"components": 80, "unique_files": 79, "browser": "156.0.8078.4", "evidence": "verified saved scenario and file hashes"}`

## 审计边界

JSON可解析、声明Schema子集、ID唯一、关联ID、索引路径、Markdown链接、来源Commit/行范围/SHA256、全部支持文本文件快照哈希、Mihon干净工作树、组件/动画数量、参数证据绑定与未知值防猜测均被检查。源码参数证据记录于validation-results.json。

前四个应用与 Lilt 上游均未运行，Lilt 的独立 Go 示例未编译。Node 运行 3 个移植内核（scroll controller、loader clock、DroidDeck单边spring），模拟多刷新步长不是实际设备FPS测试。未进行原生编译、GPU 或 FPS 测量。对性能和设计意图的解释是静态分析，不是实测或官方承诺。

## 浏览器专项与已知失败

[预览清单](previews/README.md)同时覆盖组件与动画。[预览实测](preview-validation.json)记录按代号检索、逐个入口和独立动画操作。共用页面按各控件测试范围解释，不代表每条原生轨道均已实测。

[组件 HTML 演示总览](demos.html)覆盖所有组件。逐项操作、窄屏、减少动态和文件哈希见[实测记录](component-validation.json)。这里只验证已保存的记录、关联及文件哈希，不执行原生应用。

Smooth Option Switcher 两份参考页和独立示例经无头 Chromium 单独运行。本审计只核对留档哈希和观测值。上游快速往返断言三次有一次失败，收起期间存在点击旧标签的风险。[证据与复现](projects/smooth-option-switcher/references/browser-checks.md)。审计通过不代表该问题消失。原生和 React 框架片段仍未编译。
