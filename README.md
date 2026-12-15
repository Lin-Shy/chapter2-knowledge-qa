# 第2章知识问答：Windows独立工作区
2026-11-23按用户明确分工，第2章完整源码保留并维护在 `D:/1/graduation-projects/chapter2-knowledge-qa/`。源码从第3章拆出后曾临时迁入Linux，本轮已完整迁回Windows；5,639个文件、249,908,505字节逐文件SHA256一致，现有54项接口测试通过，原有缓存和维护材料保留。Linux仅维护第3章。

共享检索能力experiments/retrieval_method服务于第2章的不同检索后端，归本项目。知识LLM配置与问答核心也归本项目；第3章保留自己的OpenFOAM领域服务及principia-domain MCP。两者不通过旧目录兼容链接相互加载。

原DSH完整Git历史、原未提交状态及原始源码包已校验保留；移动清单记录旧路径、文件数和哈希。当前拆分不改写Git历史、冻结协议、51,300项终态或评分，不启动任何工作器。旧检索原型及其测试继续保留历史身份；源码中已退役模块不恢复。

独立Git工作区已就绪；原始历史保留在原DSH完整历史及Windows私有迁移包中，见 `MIGRATION_ORIGIN.json`。`.local/`中的模型/HF缓存和旧环境不纳入Git。现有 `.local/knowledge-qa-venv/Scripts/python.exe` 已在新路径实际调用成功，Python 3.11.5、`pip check`及指定的54项无模型接口测试通过；不据此宣称旧环境内所有命令行启动器均可迁移。

本项目已在该环境正常editable安装，知识MCP模块导入成功，缺失的构建和运行依赖已补齐，依赖检查及54项接口测试复查通过。当前开发环境版本记录在本轮私有维护目录，不替代冻结实验环境身份。

在本目录运行维护检查，例如：

```powershell
& .local/knowledge-qa-venv/Scripts/python.exe -m pytest tests/test_chapter2_common_qa_interface.py tests/test_chapter2_knowledge_guard.py -q
```

正式协议 `95a4872aacdd`、三模型/两模式及51,300项终态不变，旧工作器与补跑继续退役。当前成绩只读[正式入口](../graduation-experiment-results/chapter2_retrieval/current/README.md)及其 `index.json`，配置和历史脚本不构成启动授权。2026-11-23迁移维护模型请求0、实验0、评分0。

[目录拆分与核验记录](../graduation-experiment-results/maintenance/chapter2_workspace_separation_20261123/README.md) · [题集](../graduation-datasets/chapter02_knowledge_qa/README.md) · [研究设计](../graduation-thesis-materials/graduation-research/chapters/chapter02.md)。
