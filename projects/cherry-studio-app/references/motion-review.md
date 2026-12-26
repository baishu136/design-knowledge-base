# cherry-studio-app 动画复核 · 2026-12-14

基线 [`e6d157d2ea60`](https://github.com/CherryHQ/cherry-studio-app/tree/e6d157d2ea604ef65d38ca14e88ba92de706ad8a) · 复核 main [`905e795884ae`](https://github.com/CherryHQ/cherry-studio-app/tree/905e795884ae816040b55c0031b11c92b4407d87)。新快照按 Git 树校验 6378 个文件，复核所引文件的 SHA-256，根许可文本与基线一致。 [版本 0.7.1](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/package.json)。

每行按规格来源归档。文件变化仅表示字节不同，具体行为以右列和单项规格为准。旧编号沿用原版本。新增动画以各自来源为准。浏览器验证仅涵盖独立演示，原生还原程度尚待同机对照。

[逐文件哈希和复核链接](motion-review.json) · [全部预览](../../../previews/cherry-studio-app/README.md)。新增快照在排除测试、资源等路径后有 143 个新增或有变化的文本候选文件命中动效词，命中量不代表动画数量。

| 动画 | 规格提交 | 引用文件 | 核对结果与限制 |
|---|---|---|---|
| [离散滑杆磁吸（1611）](../animations/effort-slider/README.md) | `e6d157d2ea60` | 有变化 | 磁吸按半档半径的 smoothstep 重写。基线跨档即提交，新版 seek 只通知档位，finish 在成功释放后提交。演示可切换提交策略。 |
| [图片生成珠光 Shader（1612）](../animations/foil-loader/README.md) | `e6d157d2ea60` | 有变化 | 保留 2400 ms 周期与时间步上限。重建方向、三段光场、条纹与闪点，噪声和色域由 Canvas 近似。 |
| [图片捏合/双击缩放（1613）](../animations/image-zoom/README.md) | `e6d157d2ea60` | 有变化 | 补充双指及平移边界。基线 withTiming 未声明时长。新版 useImageZoom 拆出 240 ms timing 和 300 ms 回弹，示例按基线交互。 |
| [可中断展开菜单（1614）](../animations/menu-panel/README.md) | `e6d157d2ea60` | 有变化 | 核对展开与收回使用不同缓动，面板定位及系统触觉仍由宿主决定。 |
| [原生底部面板高度跟随（1615）](../animations/native-bottom-sheet/README.md) | `e6d157d2ea60` | 有变化 | 底部吸附的真实结算时长由依赖决定。浏览器不能覆盖原生嵌套滚动争用。 |
| [短语弹簧切换（1616）](../animations/rotating-text/README.md) | `e6d157d2ea60` | 有变化 | 由临界阻尼近似改为 k=248、c=31.5、m=1 的双实根解。600 ms 只限定采样窗口。 |
| [固定槽位的图标替换弹簧（1617）](../animations/icon-swap/README.md) | `905e795884ae` | 新增 | 外框与命中区固定，替换字形从 85% 弹入。透明度封顶后，大小仍可越过 100%。 |
| [头像描边闪光与额度弧交接（1618）](../animations/avatar-quota/README.md) | `905e795884ae` | 新增 | 装饰环上短高光只掠过一次。数据到达后装饰层淡去，同一圈线退到剩余额度。 |
| [底部标签栏液态玻璃放大镜 Shader（1619）](../animations/bottom-tab-loupe-shader/README.md) | `905e795884ae` | 新增 | 可拖拽液态玻璃放大镜滑过底部导航栏，沿透镜边缘产生光学折射畸变、微弱色散与高光镶边，左右保留 24 px 溢出画布避免光晕裁切。 |
| [5×5 程序化点阵加载器（1620）](../animations/dot-matrix-loaders/README.md) | `905e795884ae` | 新增 | 三套 5×5 点阵数学波形循环：Square19（1700 ms Lissajous 轨迹）、Square20（1600 ms 周界扭转）与 PrismSweep（1400 ms 对角棱镜扫光）。 |

### 补充源码

- [新版图片缩放的定时与释放](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/src/frontend/hooks/useImageZoom.ts#L15-L20)
- [新版滑杆 seek 与 finish](https://github.com/CherryHQ/cherry-studio-app/blob/905e795884ae816040b55c0031b11c92b4407d87/src/frontend/features/chat/components/ChatInput/effortSlider/hooks/useEffortSliderGesture.ts#L96-L145)
