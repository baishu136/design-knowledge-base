# 语义层次与主题边界

[Lilt 的前景与强调](../../projects/lilt/design-language/colors.md)默认同为白色，两者的语义仍应分开。主题压缩到单色时，把焦点交给反色或轮廓，选中交给方心、圆点或横线，持久状态与输入焦点分别验收。

四个应用项目都把语义角色与基础色分离，但实现不等价。Cherry Desktop运行时输入可以覆写主题强调；Mobile分离固定control-active与随主题primary；Mihon可动态生成Monet色，并有AMOLED覆盖；DroidDeck的Palette动态生成还需要渐变采样和对比度修正，Paper并不表示浅色主题。

[Smooth Option Switcher](../../projects/smooth-option-switcher/design-language/colors.md)只给局部具体值。建议先提取“轨道 / 主选区 / 次选区”三组前景与背景关系，再映射到应用已有 Token。无障碍版是层叠覆盖，不能当作独立深色主题。

通用提炼（inferred）：先定义角色和成对前景，再选调色板；布局分组先靠间距、对齐、文字层级，浮层再使用阴影或scrim。移植必须保留禁用、危险、选中与焦点的非颜色线索。

不适用：把CSS背景透明混合结果直接转换成固定Android hex，或把一个主题的数值覆盖所有深色/动态主题。CSS color-mix和OKLCH尚需目标渲染能力及对比度实测。

来源：[Mobile颜色](../../projects/cherry-studio-app/design-language/colors.md)、[Mihon颜色](../../projects/mihon/design-language/colors.md)、[Desktop颜色](../../projects/cherry-studio/design-language/colors.md)。

新增来源：[DroidDeck Palette](../../projects/droiddeck/design-language/colors.md)。Palette某一对前景/渐变达到算法阈值，不能泛化为全界面已通过无障碍测试。

新增五项目语义边界：[Uiverse Galaxy](../../projects/uiverse-galaxy/design-language/colors.md)无跨片段全局色板，单文件 `--*` 仅作局部胶囊；[UI Moments](../../projects/ui-moments/design-language/colors.md)以无彩黑白灰阶突出物理形变，且与仓内第三方框架示例隔离；[Ghost Downloader 3](../../projects/ghost-downloader-3/design-language/colors.md)由系统强调色驱动 Fluent 桌面材质，与同仓 Android Compose 色彩体系完全分立；[CyIME](../../projects/cyime/design-language/colors.md)通过 WCAG 4.5:1 自动对比度保护与三层键面降级确保透底玻璃可读性；[Token Monitor](../../projects/token-monitor/design-language/colors.md)用去色相 Light/Dark 玻璃防止 Liquid Glass 放大暖偏色，并用 Rec.601 感知亮度自动翻转表面与成功语义色。
