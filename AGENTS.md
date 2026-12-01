# 第2章独立实现维护
正式协议95a4872aacdd及51,300项任务的冻结证据不因迁移改变。当前成绩只读graduation-experiment-results/chapter2_retrieval/current/index.json，禁止启动正式、补跑或恢复工作器，不从历史快照拼接当前成绩。
问答实现、检索后端、知识资源、模型配置与相关测试属于本目录；第3章不默认加载本服务。研究侧评分、参考答案和人工记录不得成为生成输入。
源码迁移已完成；当前只做文档、路径维护和明确指定的无模型检查，不发模型请求、不重评分、不运行仿真。历史模块已退役的测试保留历史身份，不为跑旧测试恢复旧工作器。
第2章源码开发与维护位置为Windows的D:/1/graduation-projects/chapter2-knowledge-qa/，包括独立Git工作区、检索资源、配置、测试与原有缓存。Linux仅维护第3章，第3章不加载本项目。私有配置不提交Git、不打印，模型鉴权未在本轮测试。正常维护检查可使用.local/knowledge-qa-venv/Scripts/python.exe调用pytest；只执行明确指定的当前接口测试，不运行历史工作器或全量实验。
