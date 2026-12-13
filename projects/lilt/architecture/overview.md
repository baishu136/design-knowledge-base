# overview

### 一帧如何产生

Go 1.27 模块。主循环与 desktop 驱动的 dt 上限均为 0.1 s。ui.frame 在 frameMu 下依次排空输入、更新可见节点、回收层、anim.Step、按需布局与首焦点、更新光标。needsDraw 为假则跳过绘制，否则清屏，画非 Toast 层、光标、Toast，再 Flush。ui.Do 不可嵌套。Offset 运动一般走重绘，文字变更会 Relayout。internal/reel.Record 提供 silent 录制路径，未在本次运行。

### 求解与中断

Response 是响应参数（秒），不规定结束时刻。ω=6.2831855/Response，k=ω²，c=2ζω，ζ 为 Damping。没有独立质量字段。以 x=当前位置−目标表示误差，将 dt×TimeScale 拆成 floor(dt缩放后×240)+1 个等长子步，先更新 v，再更新 x。Ease 分支清零速度，误差乘 expNeg(ωdt)，源码用 Padé 近似和重复平方，参数大于 16 返回 0。默认 |x|<0.05 且 |v|<0.5 吸附，控件可改精度。Set 换目标保留速度，Jump 直接定位清速，Shift 只移当前值，Kick 叠加速度。Get 叠加父值，Current 只读自身。

### 性能推断与验证建议

active 初始容量 64，静止时交换删除，容量可增长。TimeScale=0 不等同于安全跳到终态，控件计时器仍读原 dt。建议减少动态时显式落位并保留可读状态。分开量化 CPU 积分、节点遍历、填充与面板传输，在目标设备采集输入到 Flush 的延迟分布和发送字节。SH1106 可从 Display 的页处理检查实际流量。固件不能预设浏览器合成线程或 GPU。高刷新下复查按采样外推的拖动，低端先关波形、减少刷新与移动文字。未测 FPS、内存或设备温升。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`go.mod:1` — `module`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/go.mod#L1)
- [`lilt.go:92` — `run`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/lilt.go#L92)
- [`driver/desktop/desktop.go:128` — `Update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/driver/desktop/desktop.go#L128)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
- [`ui/app.go:77` — `Do`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L77)
- [`ui/layout.go:79` — `Arrange`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layout.go#L79)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`driver/sh1106/sh1106.go:221` — `Device.Display`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/driver/sh1106/sh1106.go#L221)
- [`gfx/canvas.go:102` — `Canvas.roundSpans`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/gfx/canvas.go#L102)
- [`ui/layers.go:322` — `layerStack.update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L322)
- [`widget/scroll.go:150` — `Scroll.wave`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/scroll.go#L150)
- [`internal/reel/reel.go:91` — `Record`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/internal/reel/reel.go#L91)
