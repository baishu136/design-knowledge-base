# 结构化协议 v1

JSON Schema使用draft2020-12。source要求固定40位Commit、64位SHA256和1-based行。动画参数中null表示未知；不要用required误解为该字段必须存在确定数值。

validate.py执行这些Schema所使用关键词的标准库子集校验（type/required/properties/items/enum/pattern/minimum/minItems/$ref），并独立检查路径、关联、源码哈希和参数证据。它不是通用JSON Schema实现；后续扩展Schema关键字时须同步校验器，或改用完整合规validator。

组件和动画规格使用四位字符串 code 作为稳定别名，display_name 以全角括号和代号结尾，preview_path 是相对知识库根目录的 HTML 文件路径。所有预览都保留在 example_paths，附加浏览器演示的元数据位于动画的 preview/example.json。新增的浏览器示例按 component-example.schema.json 存储。共用的动画页面继续使用原 example.schema.json，按组件 ID 分别审计交互。

可信度词可组合，runtime范围另记录；源码确认、改编方式和实际运行是不同维度。不要把它们压成单一confidence分数。
