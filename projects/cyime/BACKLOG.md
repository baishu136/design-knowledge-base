# 覆盖范围与后续任务

状态：首轮核心系统完成建档；不是全量细读完成。全仓词法候选扫描共1633条命中，非test/fixture/stories命中1142条；同一动画可有多个命中，import也可能命中，禁止把这两个数当动画数量。

| 优先级 | 任务 | 验收条件 |
|---|---|---|
| P1 | Android 真机与多厂商验证 | 在 Android 9–15（含 API <33 降级与三星 SemBlurInfo）实测三态键盘切换、AGSL 液态玻璃帧率与多指快速连击不丢字 |
| P1 | 无障碍与隐私核对 | 实测实时字幕浮窗、语音锁存与 TalkBack / 减少动态（ANIMATOR_DURATION_SCALE=0）下的行为与回退 |
| P2 | 更多视觉与输入模块 | 继续建档动态背景自适应帧距、蜂窝六边形键盘、实体键盘悬浮候选条与 Visual Lab 主题编辑器 |
| P2 | 商标与模型边界 | 任何衍生构建严格替换 Xime/CyIME 商标、包名与非商用 CC-BY-NC 模型资产 |

检索[候选清单](references/animation-discovery.json)，按path与categories去重后挑选。每增加一个条目必须真实阅读实现、绑定固定Commit、补sources和许可证；发现不存在某类型不创建占位动画。当前未建立录屏/截图目录，因为没有真实运行素材。
