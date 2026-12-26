# LiquidGlassKeycap 液态玻璃透镜与对比度自保键帽（9504）

`cyime.component.liquid-glass-material-keycap` · source-verified · runtime unverified

[在线操作](https://baishu136.github.io/design-knowledge-base/previews/#9504) · [打开 HTML 演示](examples/demo.html) · [示例范围与验证](examples/example.json) · [组件规格](spec.json)

此页面演示浏览器中的交互，原项目验证状态单独记录。

## 用途

为键盘按键与面板提供原有/霓光/折面/磨砂玻璃/三档 AGSL 液态透镜表面，在复杂壁纸与透明底上恒保 4.5:1 可读。

## 结构

pointerInput（满格零死区）→ padding（键缝内缩）→ keyGlow（键缝光+压弹+粒子）→ 底层折射/脆边影 → clip+底色 → 顶层 AGSL 凸透镜或光学配方。

## 参数

STANDARD（0.75dp 描边 / 5dp 底折射 / 色散 0.03）、STRONG（9dp 透镜 / 18dp 弯折 / 色散 0.10）、STRONGEST（12dp 透镜 / 30dp 弯折 / 色散 0.16 / 饱和 1.4）；按下高光 1.35x。

## 交互状态

静止、按住（描边加粗 1.6x + 叠微白）、高亮、盲打隐面（跳过绘字保留读屏与手势）、禁用降透。

## 输入、输出与状态

Modifier.liquidGlassCap(cap, radius, highlight)、Modifier.visualMaterial(style, radius, level)、frostedKeyColor(...)。

## 反馈与生命周期

全进程单例编译 AGSL 着色器；低版本或无底图平滑降级为路径缓存亮边；透镜仅计算外圈 bevel，中心提前 return 保护字符锐度。

## 框架无关迁移

任何透明 UI 均应按最坏纯白/纯黑底静态求解最小不透明度（legibleOver）；降透暗键须做 1/opacity 色相补偿防发灰。

## 最小用法（说明性片段，未编译）

```
Box(Modifier.keyGlow(cap = Modifier.clip(shape).background(frostedKeyColor(...)))) { KeyLabel() }
```

## 限制

蜂窝六边形键（源码自动跳过圆角矩形液态高光）；无法读取背后像素的实时模糊窗只绘方向高光。

## 源码

- [`app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlass.kt:104` — `liquidGlassCap`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlass.kt#L104)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlassStrength.kt:90` — `LiquidLens class`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlassStrength.kt#L90)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMaterial.kt:32` — `materialSurface`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMaterial.kt#L32)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyButton.kt:142` — `KeyButton`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/KeyButton.kt#L142)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt:132` — `GLASS_LABEL_CONTRAST`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt#L132)
