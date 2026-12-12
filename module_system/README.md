# GangsOfSinCity — Decompiled Module System (Python 3 / Warband 1.174)

本目录包含从 `GangsOfSinCity` 已编译 `.txt` 文件完整无损反编译得到的 **Mount & Blade: Warband 1.174 Module System**（Python 3 兼容），可直接修改并重新编译，用于后续迭代与二次开发。

## 目录结构

- `module_*.py`（25 个核心模块 + `module_info.py` / `module_constants.py` / `module_variables.py` / `module_info_pages.py` / `module_postfx.py`）：
  - 保留原始全局变量名（`variables.txt` 中 499 个变量已写入 `module_variables.py` 的 `reserved_variables`，保证存档变量索引兼容）
  - 保留原始快速字符串（`"@..."`）、对话状态名、所有实体符号 ID（`trp_*`、`itm_*`、`fac_*`、`scn_*`、`script_*`、`mnu_*`、`p_*`、`pt_*`、`qst_*` 等）及 `try_begin`/`else_try`/`try_end` 自动缩进
- `header_*.py` & `process_*.py`：Python 3 兼容的战团 1.174 标准头文件与编译器
- `ID_*.py`：各模块编译生成的符号索引表
- `build_module.sh`：Linux / macOS 一键构建脚本

## 编译方法

```bash
# 直接编译输出到仓库根目录（覆盖 Mod 根目录下的 *.txt）
./module_system/build_module.sh

# 或输出到独立测试目录（不改动当前仓库 *.txt）
MB_EXPORT_DIR=/tmp/gosc_build/ ./module_system/build_module.sh
```

编译完成后，可运行根目录校验脚本进行全量静态检查：

```bash
python3 tools/validate_mod.py
```

## 说明

- 原 Mod 基于 M&B 1.011 编译（`itemsfile v2`、`troopsfile v1`、`soundsfile v2`、`dialogsfile v1`）；使用本目录重新编译后，这 4 个文件会自动升级输出为标准战团 1.174 格式（`v3`/`v2`/`v3`/`v2`），其余 22 个 `.txt` 与原文件逐 token 100% 一致。
- `module_dialogs.py` 中保留了原版 Mod 遗留的 3 个悬空目标状态（`member_wilderness_talk`、`member_inn_talk`、`sell_prisoner_outlaws_finished`），编译时仅提示 `Output token not found`，后续可在二次开发中按需补齐或重定向至 `close_window`。
