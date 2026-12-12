# WorkBuddy 每日签到 Skill（坐标点击版）

`wb-daily-checkin` 是一个供 Codex 等 Agent Skills 兼容工具使用的 Windows 本地 Skill。它在 WorkBuddy 客户端中按顺序点击“头像 → 签到领积分 → 签到按钮 → 关闭弹窗”。

<!-- project-support:start -->
> 如果本项目对你或你的 AI 开发有帮助，下载使用或借鉴后，欢迎点个 [Star](https://github.com/EagleRanger/wb-daily-checkin) 支持，也让更多有同类需求的人找到它。
<!-- project-support:end -->

## v2.0.1 更新

配置和日志使用 `WB_CHECKIN_HOME` 或 `%LOCALAPPDATA%/WB-Daily-Checkin`。新增 `--check-config` 离线校验。仅在窗口已经打开且未最小化时使用 `--dry` 试算。按校准宽高分别核对变化，恰好 10% 可通过，超过则停止。

从[正式发布页](https://github.com/EagleRanger/wb-daily-checkin/releases/latest) 选择自定义 ZIP。对照该版本 SHA-256，解压到新目录，进入含有 `distribution.json` 的目录，用 `python -B verify_distribution.py` 验证文件。

升级前将旧版备份到 Skill 搜索路径外，核对后再移出原目录。先在独立目录验证新版。需要回滚时，保留新目录并移到其他位置，确认原路径空闲后放回旧备份。 保留本机的旧配置。首次升级可将原 `scripts/wb_points_config.json` 复制到上述数据目录，已有新配置时保留它。先检查配置，再试算坐标。只允许对本人账号操作，校准和实际点击均需要用户对本次前台操作明确授权。

> v1.0.0 使用的 WorkBuddy 内部接口已随软件更新失效。v2.0.0 改用本地界面坐标点击，不再读取 JWT，也不直接调用签到接口。

## 关键边界：每台电脑都要先校准

脚本保存的是按钮相对 WorkBuddy 窗口的宽高比例，可以吸收一部分窗口移动和等比缩放差异，但不能保证跨机器直接通用。接收方不应复制别人的 `wb_points_config.json`，而应在自己电脑、自己常用的窗口状态下重新校准。

以下情况都应重新校准：

- 更换屏幕、分辨率、Windows 显示缩放比例或主显示器；
- 改变 WorkBuddy 窗口大小、最大化状态或界面缩放；
- WorkBuddy 升级后菜单、按钮、弹窗或文字位置发生变化；
- 更换系统语言、主题、侧边栏状态，或发现试跑坐标与按钮不再对齐。

## 安装

1. 安装 Windows 10/11、WorkBuddy 桌面客户端和 Python 3.8+。
2. 将 [`skills/wb-daily-checkin`](skills/wb-daily-checkin) 整个目录复制到 Codex Skills 目录。也可以从 Releases 下载 ZIP，解压后安装其中的 `wb-daily-checkin` 文件夹。
3. 进入复制后的 `wb-daily-checkin` 目录并安装依赖：

```powershell
Set-Location "$env:USERPROFILE\.codex\skills\wb-daily-checkin"
python -m pip install -r requirements.txt
```

## 首次对接流程

1. 打开并登录本人的 WorkBuddy，把窗口调整到以后定时执行时会保持的常用大小和屏幕。
2. 双击 Skill 目录下的 `校准.bat`。
3. 校准开始后，手动依次点击：头像、签到领积分、弹窗签到按钮、关闭弹窗。期间不要点其他位置；完成后将鼠标停住 3 秒。
4. 配置与日志保存在 `WB_CHECKIN_HOME` 或默认的 `%LOCALAPPDATA%/WB-Daily-Checkin`。仅无新配置时读取旧 `scripts/wb_points_config.json`。先用 `--check-config` 离线核对四点和窗口尺寸；每个比例须满足 `0 <= x < 1`。顺序不对时请重新校准。
5. `--dry` 只试算已经打开且未最小化的窗口，不启动或还原客户端：

```powershell
python scripts/claim_wb_points.py --check-config
python scripts/claim_wb_points.py --dry
```

6. `--dry` 只会计算和打印坐标，不能证明按钮真实对齐。首次真实执行必须由本人在场观察；核实按钮命中和页面结果。

## 本次获准后执行

```powershell
python scripts/claim_wb_points.py
```

运行时会移动鼠标、抢占前台并点击界面。执行期间不要操作鼠标，也不要让其他窗口遮挡 WorkBuddy。锁屏、断开的远程桌面或无交互桌面可能使界面点击失效。

退出码 `0` 只代表四步点击序列已执行，不代表脚本已识别服务端签到结果。需要通过 WorkBuddy 页面上的当日状态或积分变化完成验收。

## 隐私与安全

- 仅用于用户本人已登录且有权操作的本机 WorkBuddy 账号。
- 发布包不包含账号、JWT、个人坐标配置或运行日志。
- `wb_points_config.json`、`claim_ui.log`、`calibrate_debug.log` 和 `calibrate_error.log` 只应保留在当地。
- 坐标点击依赖界面稳定性；任何版式变化都可能导致误点，不能把脚本运行完成当作签到成功。

## 版本说明

- `v1.0.0`：内部 API/JWT 版，已因 WorkBuddy 升级失效，仅作历史留档。
- `v2.0.0` 使用坐标校准和界面点击。
- `v2.0.1` 增加离线检查、用户数据目录和窗口尺寸边界检查。

## 贡献

- EagleRanger：坐标点击方案、实机开发与需求验收。
- OpenAI Codex：Skill 规范化、迁移引导、风险边界、打包验证与发布协作。

## 许可证

[MIT](LICENSE)


<!-- windows-app-automation-collection:start -->
## 独立项目与总索引

本仓库是独立项目，源码、使用说明和发布下载均在本仓库维护。

[查看全部项目索引](https://github.com/EagleRanger/windows-app-automation-skills) · [下载本项目](https://github.com/EagleRanger/wb-daily-checkin/releases/latest)。索引不代替本项目，也不是安装依赖。
<!-- windows-app-automation-collection:end -->
