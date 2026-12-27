# 实现原理

关键帧偏移 0 和 0.5 都保持 scale .98、透明度 0，末帧恢复。全局 ease-in 影响采样，因此 0.5 不能直接写成固定毫秒延迟。分析：减少文字交叠。

## 生命周期与快速触发

若插入后立即删除，旧轨道需交还给删除分支。示例从当前可见状态重定向。

## 框架无关行为

输入：观察到真正新增的节点

状态从 `{"scale": 0.98, "opacity": 0}` 到 `{"scale": 1, "opacity": 1}`。

以 spec.json 的 properties 与 timing 建立轨道；null 参数必须追溯依赖或由目标项目单独决策，并标注 adapted。业务状态先提交；退出中的节点只保留绘制，不继续接收旧业务动作。

手势：本实现没有直接手势轨道；通过状态驱动。

## 无障碍

初始化检查 prefers-reduced-motion。默认配置尊重偏好，插件或显式覆盖需单独处理。

## 性能（静态分析，无 FPS 或内存实测）

先布局再播放，透明阶段仍在文档流。批量插入时限制并发节点。

## 迁移边界

保留输入、输出与中断语义，再选择目标框架的动画 API。不要把一个框架的 spring 参数直接视为另一个求解器的同等节奏。原始属性的布局/绘制成本不能由“GPU 加速”概括。

- [`src/index.ts:722` — `add`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L722)
- [`src/index.ts:569` — `options`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L569)
- [`src/index.ts:1162` — `autoAnimate`](https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts#L1162)
