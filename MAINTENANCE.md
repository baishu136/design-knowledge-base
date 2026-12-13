# 持续更新流程

1. 新版本下载到新的Commit命名快照；保留旧快照和本库资料。记录获取方式、分支、Commit日期、归档哈希。
2. 对比旧/新Git树或file-inventory SHA256，先筛选UI、主题、motion、依赖锁文件的变化。不得在原快照安装/格式化/构建。
3. 利用source-map找到受影响资源；变更设计意图与实现参数分别复核。更新依赖默认值时记录依赖版本与来源，仍未知则null。
4. 更新tools/author.py中的来源与分析；资源ID沿用，废弃项添加superseded_by而非复用旧ID代表不同效果。
5. 当前scan缓存以manifest.commit命中；切换Commit必须用全新manifest或删除**知识库生成缓存**后重扫，不能只手改manifest骗过缓存。原始文件不删。
6. 重建项目资料，运行check-examples与validate。原生平台示例要在独立宿主工程验证，禁止把源码静态验证提升为runtime。
7. 更新示例example.json、CHANGELOG、EXECUTION-REPORT和BACKLOG；重新生成CATALOG。检查所有关联ID、路径和出处。

## 补充版本

本轮逐项来源见[复核表](shared/comparisons/motion-review-20261214.md)。tools/author_review.py 管理增量来源、差异和候选，tools/demos/review.py 编写新增交互。除基线快照外，还需在知识库的同级目录还原各 manifest.motion_review.source_snapshot 指向的四个只读快照。按仓库与完整提交下载，使用 motion_review.archive_sha256 及 Git 树核对文件内容，保留目录层级和行尾。元数据可直接从各项目 references/motion-review.json 读取。Lilt 和 Smooth Option Switcher 沿用基线树。

复核新版本时保留旧报告与固定提交。逐条确认实际使用的来源，维护 validate.py 的数值证据，更新受影响的手势与中断用例。示例或录制工具变化后重新生成相应动图。切勿仅更新哈希来绕过校验。

## 当前结构

author.py为本轮人工分析内容的可重放作者数据；build.py为通用写入与候选扫描；publish.py为索引/文档模板；validate.py为结构、路径、参数证据与来源完整性检查。每次修改生成文件，先核对对应作者入口。未来可将author数据拆为每项目文件，但不得把不同项目的规则合并。

技能源文件位于skills/design-knowledge-base，安装副本位于用户自己的Codex技能目录。更新技能代码后同步安装副本，保留本机config.local.json；它不随Git分发。运行python tools/check-skill.py验证跨目录检索、路径优先级与主题继承，不需要联网或运行上游项目。

## 组件 HTML 演示维护

在 tools/demos 下按项目编写组件内容、样式、交互和差异说明，在 __init__.py 注册。frame.html 生成无外部依赖的单页，gallery.html 生成可按组件 ID 定位的演示总览。同项目父子控件可通过作者数据的 example_paths 复用完整交互页面。不要手改生成页面。组件的 ID 形如 droiddeck.component.focus-host，浏览器示例 ID 形如 droiddeck.example.component-focus-host。

在知识库根目录依次运行以下命令。浏览器检查依赖已有的 Playwright 与 Chromium，可通过 CHROME_BIN 指定可执行文件。测试只打开本地演示，默认不写报告，显式 --record 才保存全部通过的记录。

```text
python tools/author.py
python tools/publish.py
node tools/check-components.cjs --record
python tools/publish.py
python tools/validate.py
```

首次 publish 建立入口。测试后再次 publish，把实测记录关联到 example.json 和索引。常规审计不启动浏览器。改动 HTML 或测试脚本会让旧证据失效。原生与 HTML 运行状态始终分开。

## Web 参考页

Smooth Option Switcher 的上游是插件仓库。先核对插件版本、许可边界与 references 的 O/D/R/A 注释。新快照使用按提交固定的 codeload ZIP。更新 tools/author_switcher.py 的参数和行绑定时，同时核对动画证据与来源等级。tools/check-switcher.cjs 仅读本地参考 HTML/CSS 和中文示例。用已有 Playwright 和 Chromium 运行 `node tools/check-switcher.cjs`。审阅结果后加 --record 更新记录和示例截图，按实测同步 browser-checks.md、example.json、索引及验证范围。保留已知失败和重现步骤。普通 validate.py 核对这些记录，不能替代重新运行浏览器。

## GitHub 在线展示

GitHub Pages 从公开仓库 main 分支根目录发布。保留 .nojekyll 和 index.html，根入口跳转至 previews/index.html。tools/previews.py 中的 SITE 和 ONLINE 定义站点与代号链接，换仓库时同步检查 HTML 模板中的 GitHub 说明链接。提交前排除本机配置、未授权资产和私有资料。

本库的 GIF 来自独立 HTML 演示。在确认演示代码和依赖后，使用已有的 Node、Playwright、Chromium 与 sharp 0.35.6 运行 `node tools/record-motion.cjs`，或将要更新的四位代号列在命令末尾。新动画先给脚本补录制动作。脚本只打开本地页面，录制前先生成 HTML 与 previews/index.json。每次改动录制脚本后应重录全部。录制只作为可视预览，源 HTML、脚本和 GIF 的哈希保存在 previews/recordings.json。

录制后重新运行 author.py、publish.py 并按下节复测。在线部署完成后检查站点、代号直达、嵌入演示、返回项目和说明链接。GitHub 上的项目清单与动画 README 均应可直接看图并点击进入交互页。

## 两级预览

先在 previews/codes.json 明确分配代号，所有代号永久绑定原 ID。tools/previews.py 维护项目清单、跨页链接和演示复用关系。独立动画 HTML 来自 tools/demos/motion.py，分析资料与移植代码仍在各自项目目录。不要覆盖原有框架示例。

按顺序运行 tools/author.py、tools/publish.py，使用已有的 Playwright 运行 node tools/check-components.cjs --record 和 node tools/check-previews.cjs --record。两者成功后再次执行 tools/publish.py 和 tools/validate.py。检查预览清单、HTML 与证据摘要一致。屏幕适配或演示代码变更后要重新采集。原始控件运行状态不得由 HTML 检查推导。

## Lilt 更新

固定 release 标签与 main 提交，另查 dev 的差异。在独立目录核对归档与 Git 树，记录 references/acquisition.json。维护 tools/author_lilt.py 的来源、Token 和动画，核对 tools/validate.py 的数值证据。变更扫描规则时也要刷新 file-inventory 和 animation-discovery 的同提交缓存。组件行为演示由 tools/demos/lilt.py 生成。用原生 Go 工具链单独检查 edges.go，设备图形和指针的验证留在相应 BACKLOG。浏览器检查不改变上游的运行标记。

## 快照获取说明

Cherry两仓及DroidDeck使用GitHub codeload按Commit获取归档并记录SHA256；Mihon使用depth1 Git clone。DroidDeck归档未递归包含MaliBridge/Syncthing子模块，覆盖仅指超级项目已有文件。仓库之外的源码不是知识库发布物的一部分；归档/复制时同时保存所需来源和许可证。早期中断的cherry-studio与cherry-studio-app克隆目录、以及desktop review-files只用于获取过程，均不是manifest指向的分析快照；不纳入覆盖率。
