# 手势导航的坐标与终点

以下为跨项目分析。各项目独立规格保留原始参数，示例只用于检验行为。

| 需求 | 阅读入口 | 决策依据 |
|---|---|---|
| 以页为单位移动 | [吸附轨道（4201）](../../projects/embla-carousel/components/snap-rail/README.md) | 持有当前位置、目标、上一模拟位置和速度。固定步频积分后插值绘制。选中页变化早于运动停稳。 |
| 到达边界后提示没有下一页 | [阻尼回拉（4702）](../../projects/embla-carousel/animations/edge-return/README.md) | 非循环时，越界距离越大，目标修正比例越高。此处手势不删除数据。 |
| 让指针下的地标在滚轮缩放时保持稳定 | [焦点缩放（5701）](../../projects/panzoom/animations/focal-zoom/README.md) | 先求变换中心到指针的局部向量，缩放时同步补偿内容坐标。对原生图片查看器还可参考 [Cherry Studio App（1613）](../../previews/cherry-studio-app/README.md)。 |
| 由按钮切换比例，再一键复位 | [指数步进（5702）](../../projects/panzoom/animations/step-reset/README.md) | 离散动作使用 CSS transition，默认 200ms。滚轮事件走即时路径。 |
| 滑走一条不重要的提示 | [Sonner（1702）](../../projects/sonner/animations/swipe-dismiss/README.md) | 方向、距离和平均速度决定是否离场。轮播的甩动力阈值不适用于此。 |

## 把可缩放内容放入轮播

以下是组合建议，未经上游集成验证。原尺寸时把水平手势交给轨道，放大时由图层负责平移。第一次有效位移后锁定接收方，在抬手或取消后释放。中途添加第二个触点应先取消轨道。保留纵向页面滚动、键盘翻页和复位入口。

验收时分开记录选中、停稳、指针下内容坐标和可访问焦点。重复操作检查事件与帧循环的回收。触控板、双指、RTL 与嵌套滚动应在目标设备验收。
