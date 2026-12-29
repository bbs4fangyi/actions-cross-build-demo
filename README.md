# 三平台自动构建演示（Windows / macOS M1 / Linux）

公开仓库使用 GitHub 标准托管运行器，免费且不限运行时长。

## 配置一览

| 运行器 | 系统 | CPU | 内存 | 磁盘 | 产物 |
|---|---|---|---|---|---|
| `ubuntu-latest` | Linux | 4 核 | 16 GB | 14 GB | `build-linux` |
| `windows-latest` | Windows | 4 核 | 16 GB | 14 GB | `build-windows` |
| `macos-latest` | macOS M1 (arm64) | 3 核 | 7 GB | 14 GB | `build-macos-m1` |

## 怎么用

1. 打开仓库顶部的 **Actions** 标签。
2. 左侧选 **三平台自动构建 (Windows / macOS M1 / Linux)**。
3. 点右侧 **Run workflow** → 选 `main` 分支 → 再点绿色 **Run workflow**。
4. 等约 2–5 分钟，三个平台会同时开跑（互不干扰）。
5. 运行完成后，拉到页面底部 **Artifacts**，分别下载 `build-linux`、`build-windows`、`build-macos-m1`。
6. 解压后就是对应系统的可执行文件，直接运行会打印系统信息。

## 换成自己的项目

改 `.github/workflows/build.yml` 里的「安装依赖」「运行测试」「编译打包」三步即可：
- Python 项目：保留现有写法，改 `requirements.txt` 和入口文件。
- Node.js 项目：把 `setup-python` 换成 `setup-node`，用 `npm ci` / `npm run build`。
- Rust / Go / C++：换成对应工具链，产物路径同步改 `path`。

## 免费额度的真实边界

- 公开仓库 + 标准运行器：免费、不限分钟数。
- 但单次作业最长 **6 小时**；免费账号同时最多 **20 个作业**，其中 **macOS 最多 5 个**。
- Artifacts 免费存储 **500 MB**（默认保留 7 天）；缓存每仓库 10 GB。
- 若改为**私有仓库**，则按分钟计费（Free 账号每月 $12 额度，macOS 约 193 分钟）。
