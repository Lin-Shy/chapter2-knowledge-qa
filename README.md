# 第2章专业知识问答

本工程在 Windows 维护，含问答实现、公开语料、知识资源、检索后端和离线测试。第3章为独立 Linux 工程。当前稿件已完成近期整改，[来源索引](../graduation-thesis-materials/graduation-manuscript/CHAPTER2_SOURCES.md)登记案例、统计和待核项。

- `experiments/chapter2/` 保存当前接口和评分规则的维护实现，`experiments/retrieval_method/` 提供检索后端。正式实验身份以[冻结实现](../graduation-experiment-results/chapter2_retrieval/release/frozen/formal_experiment/)为准。
- 不启动派发、恢复或重新评分程序。参考答案、标注和人工记录仅在维护与评分侧使用。
- 本地环境、缓存和私有配置不入 Git。迁移来源见 `MIGRATION_ORIGIN.json`。

在本目录运行维护检查，例如：

```powershell
& .local/knowledge-qa-venv/Scripts/python.exe -m pytest tests/test_chapter2_common_qa_interface.py tests/test_chapter2_knowledge_guard.py -q
```

正式协议 `95a4872aacdd`、三模型/两模式及51,300项终态不变，旧工作器与补跑继续退役。当前成绩只读[正式入口](../graduation-experiment-results/chapter2_retrieval/current/README.md)及其 `index.json`，配置和历史脚本不构成启动授权。
