# 刷题记录仓库（蓝桥杯 + LeetCode）

这个仓库用于存放个人刷题记录：

- 蓝桥杯：主要用 **Python**
- LeetCode：主要用 **C++**

内容包含：题解/代码/笔记/模板。

## 目录约定

- `summary`:总结题型(python,C++)
- `problems/lanqiao/`：蓝桥杯题目（Python）
- `problems/leetcode/`：LeetCode 题目（C++）
- `templates/`：常用模板（分别给蓝桥杯/LeetCode）
- `notes/`：总结笔记（复杂度、易错点、套路）
- `scripts/`：辅助脚本（可选）

推荐结构（示例）：

```
problems/
  lanqiao/
    2024/
      provinceA/
        A-xxx/
          README.md
          main.py
  leetcode/
    0001-two-sum/
      README.md
      solution.cpp
```

## 建议工作流（最简版）

1. 新建题目目录 + 写代码/题解
2. 提交：
   - `git add .`
   - `git commit -m "solve: lanqiao 2024 provinceA A-xxx"` 或 `git commit -m "solve: leetcode 0001 two-sum"`
3. 推送：`git push`

## 提交信息规范（推荐）

- `solve:` 解题提交（最常用）
- `template:` 新增/完善模板
- `note:` 笔记
- `chore:` 目录/工具调整

## 仓库里已添加的内容（说明）

- `.gitignore`：忽略编译产物/缓存/IDE 配置，避免把无关文件提交进 Git
- `templates/lanqiao_main.py`：蓝桥杯 Python 读入模板
- `templates/leetcode_main.cpp`：LeetCode C++ `Solution` 类模板（含可选本地调试 main）

