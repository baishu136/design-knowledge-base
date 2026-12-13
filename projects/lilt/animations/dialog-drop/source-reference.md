# 原始实现

仓库：https://github.com/chhongzh/lilt

Commit：`3dbdc3fa38260fbc0f96e63da114f181bd12f072`

- [`widget/dialog.go:16` — `NewDialog`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/dialog.go#L16)
- [`widget/button.go:105` — `Button.done`](https://github.com/chhongzh/lilt/blob/3dbdc3fa38260fbc0f96e63da114f181bd12f072/widget/button.go#L105)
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

本目录没有整段复制业务实现。哈希与精确定位保存在 [source-map](../../references/source-map.json)。按源码链接阅读原始层；spec.json 与 implementation.md 为行为分析层；examples 若存在则为第三层。许可证与署名见 [LICENSE-NOTES](../../LICENSE-NOTES.md)。
