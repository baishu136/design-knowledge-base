# materials

四层正交光学管线，严格遵循「只修饰表面、绝不模糊文字与图标」：
1. **背后窗口实时模糊**：`ImeGlassBlurWindow` 在键盘下方独立子窗调用 Android 12+ `setBackgroundBlurRadius` 或三星 `SemBlurInfo`（默认 `10dp`，范围 `0..40dp`）；顶边羽化（`16dp` / `6` 步分级子窗）消除固定键盘上沿割裂线；白色玻璃默认底厚补足至 `0.88f`。
2. **共享离屏底图与三遍盒式模糊**：`KeyboardBackdropHost` 统一窗口坐标系，后台执行 O(W×H) 三遍可分离盒式模糊。
3. **Android 13+ AGSL 液态透镜（`LiquidGlass`）**：三档 `STANDARD`/`STRONG`/`STRONGEST`（最高 `bevel 12dp`、`bend 30dp`、5 采样 RGB 色散 `spread 0.16`、饱和度 `1.4x`，键帽中心提前返回不弯折文字）。
4. **光学配方与无帽文字柔光托底**：`MaterialRecipes` 提供原有/霓光/折面三级深度；无键帽文字（候选栏/工具栏）自动叠加双层 `RenderEffect` 反色柔光托底（`4dp` 核 + `8dp` 软边）达标 4.5:1。

## 来源与状态

source-verified：上面明确的实现事实。标为“分析”的解释为 inferred；未运行原项目。

- [`app/src/main/java/com/kingzcheung/xime/settings/FrostedGlassPreferences.kt:9` — `blurRadiusDp`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/settings/FrostedGlassPreferences.kt#L9)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/GlassTopFeather.kt:27` — `GLASS_TOP_FEATHER_HEIGHT`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/GlassTopFeather.kt#L27)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/GlassTopFeather.kt:28` — `GLASS_TOP_FEATHER_STEPS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/GlassTopFeather.kt#L28)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt:110` — `WHITE_GLASS_PANEL_OPACITY`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/FrostedKeyColors.kt#L110)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlass.kt:233` — `LiquidLensShader`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlass.kt#L233)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlassStrength.kt:63` — `LiquidGlassStrength.STRONGEST`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlassStrength.kt#L63)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlassStrength.kt:65` — `LiquidLens STRONGEST`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/LiquidGlassStrength.kt#L65)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/GlassTextHalo.kt:34` — `GLASS_HALO_CORE_RADIUS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/GlassTextHalo.kt#L34)
- [`app/src/main/java/com/kingzcheung/xime/ui/keyboard/GlassTextHalo.kt:36` — `GLASS_HALO_SOFT_RADIUS`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/keyboard/GlassTextHalo.kt#L36)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/CyMaterial.kt:32` — `materialSurface`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/CyMaterial.kt#L32)
- [`app/src/main/java/com/kingzcheung/xime/ui/theme/MaterialRecipes.kt:4` — `MaterialLevel`](https://github.com/Cyletix/CyIME/blob/d989f28c0360387ee625e99d62989c4d8768835c/app/src/main/java/com/kingzcheung/xime/ui/theme/MaterialRecipes.kt#L4)
