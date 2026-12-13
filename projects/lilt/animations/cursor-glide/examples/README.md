# 双边焦点的最小数值例

original-reimplementation · 未编译。依据[行为规格](../spec.json)编写，依赖 Go 标准库。在本目录执行 `go run edges.go`，每行依次为步号、左边和右边。初始区间 [0,24] 向右，模拟第 6 步起改向左。观察前后缘互换时的宽度变化。步长 1/60 秒和示例区间仅用于本次演示。

用 float64 和 math.Exp 独立重写水平双边收敛。上游为 float32 的 expNeg 近似，本例省略焦点树、裁剪、按压、首次展开和屏幕绘制。 迁移到二维时对 Y 轴各做一次，两个轴独立判方向。请核对[上游声明](../../../LICENSE-NOTES.md)与[来源](../source-reference.md)。
