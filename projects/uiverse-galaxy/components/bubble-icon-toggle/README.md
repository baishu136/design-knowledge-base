# 胶囊图标弹性切换开关（7102）

`uiverse-galaxy.component.bubble-icon-toggle` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#7102) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

以颜色、滑块位移、拖尾短线和内部叉号/对勾双图标互换表达二态偏好（来源 Toggle-switches/Galahhad_modern-quail-75.html，作者 Galahhad）。

## 结构

<label class="switch"> 包裹隐藏 <input type="checkbox"> 与兄弟 .slider；.slider 含 ::before 拖尾短条和 .circle 圆形滑块，其内叠放 .cross 与 .checkmark 两枚内联 SVG。

## 参数

18 个局部自定义属性：--switch-width 46px、--switch-height 24px、--circle-diameter 18px、偏移 calc((24-18)/2)=3px、圆角 999px；关闭灰 rgb(131,131,131)、开启绿 rgb(0,218,80)；图标 6px/10px。

## 交互状态

未选中（左端 3px，显示叉号）；选中 :checked（右端、绿底、对勾弹至 scale(1)、投影镜像）。源码缺失 :hover、:focus-visible 与 :disabled 态。

## 输入、输出与状态

原生 <input type="checkbox"> 持有布尔 checked 状态与 change 事件；覆写局部 --* 变量即可换肤与缩放。

## 反馈与生命周期

切换 :checked 在 200ms 内同步驱动底色、滑块、图标与拖尾四条轨道；前三者带弹性过冲，拖尾条走 ease-in-out 形成微妙滞后感。

## 框架无关迁移

必改无障碍：将 display:none 改为视觉隐藏 .sr-only 并加 role="switch" 与 :focus-visible 外环；将 .slider/.circle 改加命名空间并将 left 过渡改为 transform: translateX() 避免重排；装饰 SVG 加 aria-hidden="true"。

## 最小用法（说明性片段，未编译）

```
<label class="u-switch"><input type="checkbox" role="switch" class="sr-only"><span class="u-slider"><span class="u-circle">...</span></span></label>
```

## 限制

三态 indeterminate 选择、需要跟手拖拽的原生移动开关、复杂异步确认态。

## 源码

- [`Toggle-switches/Galahhad_modern-quail-75.html:22` — `.switch custom properties`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L22)
- [`Toggle-switches/Galahhad_modern-quail-75.html:25` — `--switch-checked-bg`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L25)
- [`Toggle-switches/Galahhad_modern-quail-75.html:27` — `--switch-transition`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L27)
- [`Toggle-switches/Galahhad_modern-quail-75.html:29` — `--circle-diameter`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L29)
- [`Toggle-switches/Galahhad_modern-quail-75.html:48` — `.switch input hidden`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L48)
- [`Toggle-switches/Galahhad_modern-quail-75.html:125` — `.slider::before`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L125)
- [`Toggle-switches/Galahhad_modern-quail-75.html:140` — `.switch input:checked+.slider .checkmark`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L140)
- [`Toggle-switches/Galahhad_modern-quail-75.html:156` — `.switch input:checked+.slider .circle`](https://github.com/uiverse-io/galaxy/blob/adbd2adde0a299a3956ea288fb444ec01891ca41/Toggle-switches/Galahhad_modern-quail-75.html#L156)
