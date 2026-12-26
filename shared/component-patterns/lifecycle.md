# 可迁移组件的边界

从项目资料提炼（inferred）的组件合同：视觉参数 + 输入状态 + 事件输出 + 生命周期 + 平台能力。仅复制颜色、圆角、CSS类不是完整迁移。

- Button：busy必须阻止重复提交并提供语义；不同平台尺寸可不同。Mobile没有通用按压spring，Desktop有hover/focus，不能强行视为同一动画组件。
- Overlay：区分open（业务意图）、retained（退出绘制）、interactive（能否操作）。Mobile菜单用完成回调保留；Desktop使用Radix Presence。Mihon平板关闭立即回调，不能自动继承完整退出保证。
- Sidebar：连续拖动预览与持久化提交可不同。Desktop50~120宽预览保存为50；Mobile侧列的yielded/permanent还依赖文件面板和折叠区域，不是同一阈值体系。
- [Lilt 输入框](../../projects/lilt/components/input/README.md)允许忙时继续编辑，成功追报、失败恢复旧值。[按钮](../../projects/lilt/components/button/README.md)则忙时拒绝再次提交。将两者迁移到网络表单前先决定失败时是否保留用户后续修改。
- [嵌套方案选择](../../projects/smooth-option-switcher/components/plan-switcher/README.md)将选中值、记忆值、当前生效值分开。移植时令焦点与命中立即服从方案，避免上一状态仍可覆盖周期。只需平级单选时不必引入第二组。
- Progress：未知进度和确定0%应分别建模；Mihon源码用0分支是具体设计，迁移可改为显式mode并标adapted。

来源：[Mobile组件](../../projects/cherry-studio-app/README.md)、[Mihon组件](../../projects/mihon/README.md)、[Desktop组件](../../projects/cherry-studio/README.md)。

DroidDeck补充：[FocusHost](../../projects/droiddeck/components/focus-host/README.md)把多个控件的热边框交给同窗口Host统一绘制，跨View回退静态border。迁移要保留focus/hover/selected三种不同状态，不把装饰选中chip等同键盘焦点。其[TabStrip](../../projects/droiddeck/components/tab-strip/README.md)并未直接消费ChipGlide，不能将相似效果误记为同一组件依赖。

新增五项目组件合同补充：[Uiverse Galaxy](../../projects/uiverse-galaxy/README.md)纯 CSS 表单控件须把 `display:none` 替换为 `sr-only` 以恢复 Tab 与读屏可达性；[UI Moments](../../projects/ui-moments/README.md)的 [Hold to Confirm](../../projects/ui-moments/components/hold-confirm/README.md) 与 [Detent Dial](../../projects/ui-moments/components/detent-dial/README.md) 显式区分按住、越界回弹与提前取消，移植须移除画廊演示自动复位；[Ghost Downloader 3](../../projects/ghost-downloader-3/README.md) 的 [亚克力通知栈](../../projects/ghost-downloader-3/components/acrylic-popup-stack/README.md) 以无焦点顶层窗口加堆叠重排避免打断宿主输入，[折叠设置分组](../../projects/ghost-downloader-3/components/collapsible-setting-group-nav/README.md) 将自身折叠与依赖箭头旋转解耦；[CyIME](../../projects/cyime/README.md) 的 [三态悬浮键盘容器](../../projects/cyime/components/tri-state-floating-keyboard-container/README.md) 与 [候选气泡浮层](../../projects/cyime/components/key-choice-bubble-overlay/README.md) 将高频输入提交与修饰动效解耦，确保快速连击不丢失按键；[Token Monitor](../../projects/token-monitor/README.md) 的 [贴边凹弧停靠轨](../../projects/token-monitor/components/edge-dock-rail-and-card/README.md)、[可搜索下拉选择器](../../projects/token-monitor/components/accessible-searchable-select/README.md) 与 [局部 SVG 高斯模糊](../../projects/token-monitor/components/scoped-svg-content-blur/README.md) 严格遵循非激活聚焦、原生 `<select>` 真相源代理及透明降级自动卸载滤镜。
