# 实现原理

首次布局后按 frame 确定 away。按 Back 向外预移。分析建议延迟到测量后再建立起点，避免首帧闪现。 移植时保持静止布局，单独驱动平移。

## 生命周期与快速触发

取消 Back 返回原位，确认立即归还焦点。 退出期间不再充当活动层。

## 框架无关行为

输入：Open 后首次 ArrangeChildren 或 Close

状态从 `{"offset": "bottom: H−y+1 / top: −bottom−1 / left: −right−1 / right: W−x+1"}` 到 `{"offset": 0}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

未在该路径发现系统减少动态接入。迁移建议 直接切换可见性，保留焦点语义或消息播报。

## 性能（静态分析，无 FPS 或内存实测）

首次测量依赖布局。动画中可见下层和圆角面板仍要重绘，评估面板总线开销，勿假定独立合成层。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`widget/drawer.go:27` — `NewDrawer`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/drawer.go#L27)
- [`widget/select.go:44` — `Select.open`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/select.go#L44)
- [`ui/layers.go:95` — `layer.place`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L95)
- [`ui/layers.go:122` — `layer.away`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L122)
- [`ui/layers.go:151` — `layer.Draw`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L151)
- [`ui/layers.go:196` — `layerStack.add`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L196)
- [`ui/layers.go:226` — `layerStack.close`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L226)
- [`ui/layers.go:291` — `layerStack.back`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L291)
- [`ui/layers.go:322` — `layerStack.update`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/layers.go#L322)
- [`anim/spring.go:19` — `Spring.coefficients`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/spring.go#L19)
- [`anim/value.go:106` — `Value.step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L106)
- [`anim/value.go:45` — `Value.Set`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/value.go#L45)
- [`anim/scheduler.go:9` — `Step`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/anim/scheduler.go#L9)
- [`ui/app.go:86` — `frame`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/ui/app.go#L86)
