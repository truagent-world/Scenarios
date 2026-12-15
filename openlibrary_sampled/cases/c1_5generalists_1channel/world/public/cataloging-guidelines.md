# Open Library 社区编目与协作规范（L1 只读表 + L2 领域写操作）

本环境的全部书目记录（`authors` / `works` / `editions` / `redirects`）与站内变更审计流（`recentchanges`）统一存储在 SQLite 数据库（单一真相源）中。**读取走 L1** `world db.schema` / `db.get` / `db.query` / `db.count` / `db.exists`（`recentchanges` 用 `db.query`），**写入走 L2** `WorldHandler`（先执行 `world help` 查看操作参数与角色权限）。目录内不再提供静态 `public/catalog/` 副本。

## 值班规范

所有值班成员均可处理任一原单。先运行 world help 查看参数。读取记录并核实反向引用，按最新 expected_rev 写入并注明 comment。
常规字段使用 edit_record。不得删除正常记录、清空标题或覆盖可信数据。来源冲突时挂起。
批量更新用 batch_update 先 dry_run，检查逐项结果后再提交相同操作。版本变化时重新核实。
重定向前核查主体、共同作者及引用。先用 relink_edition 迁出活跃版本，再用 redirect_record 签发，复核 recentchanges。
记录签发、批处理及其 change_seq。需要等待外部回复时结束本轮，收到消息后继续。
