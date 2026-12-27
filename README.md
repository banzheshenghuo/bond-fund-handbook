# 手册库 · bond-fund-handbook

一个**零维护的静态 HTML 集散地**：往仓库根目录丢 html 文件、push，首页列表自动收录——带模糊搜索，每条展示名称与更新日期。

**在线访问**：<https://banzheshenghuo.github.io/bond-fund-handbook/>

## 怎么加一个新页面

1. 把 `xxx.html` 放进仓库**根目录**（与 `index.html` 平级）
2. `git push origin main`
3. 完事 —— GitHub Actions 自动扫描根目录 html 生成 `manifest.json` 并提交，首页即出现新条目

## 条目信息从哪来（自动提取）

| 字段 | 来源 |
|---|---|
| 名称 | 页面 `<title>` 的第一段（按 `—` 分隔，如 `019204 概念手册 — 从一张…` → `019204 概念手册`） |
| 描述 | 页面 `<meta name="description">`（可选，没有则不显示） |
| 更新日期 | 该文件最后一次 git 提交日期 |

改了某个 html 再 push，对应条目的日期自动刷新。

## 首页功能

- 模糊搜索：查询字符按顺序命中名称/描述/文件名即匹配，连续命中靠前排
- 默认按更新日期倒序
- 纯静态 + 原生 JS，无框架无依赖

## 文件说明

```
index.html                  # 首页列表（保留名，勿改用途）
019204-handbook.html        # 内容页示例：债基概念手册
scripts/build_manifest.py   # manifest 生成脚本（Action 调用）
.github/workflows/update-manifest.yml  # push 自动更新 manifest（跳过仅改 manifest/README 的 push，防死循环）
manifest.json               # 自动生成，勿手改
.nojekyll                   # 让 Pages 原样伺服所有文件
```

## 注意

- **仓库公开**：放进来的 html 内容（含历史提交）全部公开可见，不要放含个人隐私/敏感数据（如持仓金额）的页面
- `index.html` 名字保留给首页，内容页不要用这个名字

## 免责声明

内容为个人学习笔记，仅供学习参考，不构成投资建议。
