# 覆盖范围与后续任务

状态：首轮核心系统完成建档；不是全量细读完成。全仓词法候选扫描共14086条命中，非test/fixture/stories命中14086条；同一动画可有多个命中，import也可能命中，禁止把这两个数当动画数量。

| 优先级 | 任务 | 验收条件 |
|---|---|---|
| P1 | 样式隔离与无障碍 | 针对全仓 511 份裸标签片段、311+ 隐藏表单控件与 528 份 outline:none 制定宿主封装与键盘/读屏补丁模板 |
| P1 | 减少动态覆盖 | 原仓仅 7 份片段含 prefers-reduced-motion；移植无限循环、3D 翻转与高频滤镜前补齐静态回退 |
| P2 | 更多范式建档 | 在排除 161 份外部 URL 与第三方商标投稿后，继续筛选 Radio-buttons、Notifications、Forms 与纯 CSS Patterns 代表范式 |
| P2 | 性能实测 | 在低端移动浏览器实测 backdrop-filter、3D preserve-3d 与大面积 box-shadow/filter 的合成帧耗 |

检索[候选清单](references/animation-discovery.json)，按path与categories去重后挑选。每增加一个条目必须真实阅读实现、绑定固定Commit、补sources和许可证；发现不存在某类型不创建占位动画。当前未建立录屏/截图目录，因为没有真实运行素材。
