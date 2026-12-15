# 第2章正式实验实现与证据入口

正式协议 `95a4872aacdd` 的51,300项任务已完成，技术未决为0。有效回答及评分统一从[当前结果目录](../../../graduation-experiment-results/chapter2_retrieval/current/README.md)读取，程序以 `current/index.json` 为索引。[有效评分摘要](../../../graduation-experiment-results/chapter2_retrieval/release/planning/effective_scoring_summary.json)

## 维护口径

- 客观200题和开放100题全量评价，三模型覆盖单步和多步，证据预算6k/12k/24k字符。M为主比较，全部参数组均报告。
- 客观题程序读取显式 `final_answer`。开放题由两路评审模型分别评分，主指标取逐答均值 EAS_arith，另保留 EAS_geo 和 Strict。模型能力失败按固定分母计分，技术异常、Unknown 和未运行分别记录。
- 生成端仅访问公开题干与知识资源。参考答案、authoring、review 和人工记录限评分与维护侧。
- `formal_experiment.py` 与执行补充保留供源码核验，正式与恢复工作器均已退役。准备、预检和恢复测试仅按[冻结源码](../../../graduation-experiment-results/chapter2_retrieval/release/frozen/formal_experiment/)复核。校准核查仍依赖 recover_transport.py 的只读函数。禁止恢复旧派发或从旧路径读取、拼接当前成绩。

## 协议与证据

- [冻结协议入口](../../../graduation-experiment-results/chapter2_retrieval/release/planning/formal_experiment.json)记录题集、资源与实现绑定。
- [终态与失败摘要](../../../graduation-experiment-results/chapter2_retrieval/FAILURE_SUMMARY.md)列出最终任务终态及完整分母。
- 两批人工比较的当前统计、原始评分与复现入口见[稿件来源](../../../graduation-thesis-materials/graduation-manuscript/CHAPTER2_SOURCES.md)。第一阶段60份校准和第二阶段60份跨题验证由不同领域专家独立评分，分别报告。
