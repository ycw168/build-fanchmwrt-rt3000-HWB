# FanchmWrt for H3C Magic RT3000 HW-B (ARM64 / Linux 6.12)

专为 **新华三 H3C Magic RT3000 HW-B（硬件版本 B）** 定制的 **FanchmWrt 25.12（64位 ARMv8 / Linux 6.12 内核）** 云端自动化编译仓库。

## 硬件配置与适配状态

| 硬件模块 | 芯片规格 | 适配状态 | 说明 |
| :--- | :--- | :--- | :--- |
| **处理器 (SoC)** | Qualcomm IPQ5000 (双核 ARM Cortex-A53 @ 1.0GHz) | ✅ 完美支持 | 64位 ARM64 架构 (`qualcommax/ipq50xx`) |
| **内存 (RAM)** | 256MB DDR3 | ✅ 完美支持 | 已内置 `zram-swap` 内存压缩优化 |
| **闪存 (NAND)** | 128MB SPI-NAND (`GigaDevice`) | ✅ 完美支持 | 释放完整 **116MB** SMEM 大分区存储空间 |
| **有线交换机** | Qualcomm QCA8337 千兆交换芯片 | ✅ 完美支持 | 激活全部 **3 个千兆 LAN 口 + 1 个千兆 WAN 口** (DSA 架构) |
| **无线 (Wi-Fi 6)** | IPQ5000 (2.4G) + QCN6102 (5G) | ⚠️ 暂不可用 | 开源 `ath11k` 驱动与 HW-B TrustZone 射频复位不兼容，建议作有线主路由搭配无线 AP 使用 |

## 固件内置功能

- **系统底座**：FanchmWrt 25.12.7（Linux 6.12 内核 + `apk` 包管理器）
- **管理界面**：完整简体中文界面 + `Argon` 主题及自定义配置插件
- **网络插件**：内置 **PassWall2** 网页界面（固件体积精简至 ~24MB 以兼容 U-Boot 内存限制；刷机进入系统后可在“系统 -> 软件包”中安装 `sing-box` 核心）
- **内存优化**：默认开启 `ZRAM` 交换空间，保障 256MB 内存长期稳定运行

---

## 刷机与升级教程

### 一、 首次刷入（从原厂或已刷入 `uBootKit` 启动）

> **注意**：由于 `uBootKit` 网页端对大体积 UBI 镜像直接刷写存在缓冲区限制，强烈建议采用 **「Initramfs 内存临时启动 -> 系统后台刷写 `.bin` 固化」** 的两步法，100% 稳定不卡死。

1. 前往本仓库右侧的 **[Releases](../../releases)** 页面，下载最新编译生成的两个文件：
   - `openwrt-qualcommax-ipq50xx-h3c_rt3000-initramfs-uImage.itb`
   - `openwrt-qualcommax-ipq50xx-h3c_rt3000-squashfs-sysupgrade.bin`
2. **进入 U-Boot**：路由器断电，用网线连接电脑与路由器的 **WAN 口**，电脑网卡设置固定 IP `192.168.10.2`（子网掩码 `255.255.255.0`），按住机身 **Reset 键** 不放再通电，约 5 秒后松开，浏览器访问 `http://192.168.10.1` 进入 `uBootKit`。
3. **内存临时启动**：在 `uBootKit` 中上传 **`...-initramfs-uImage.itb`** 并启动。等待约 1 分钟（机身绿灯开始缓慢闪烁）后，将网线**改插到任意 LAN 口**，电脑改回 **自动获取 IP (DHCP)**。
4. **永久写入闪存**：
   - 浏览器打开 `http://192.168.1.1` 登录管理后台（默认用户 `root`，密码为空或 `password`）。
   - 切换到 **高级模式** → 进入 **系统 -> 备份与升级** → 点击 **刷写固件...**，上传 **`...-squashfs-sysupgrade.bin`**（取消勾选“保留配置”），确认刷写并等待自动重启即可。

### 二、 日常版本升级

已运行本固件的用户，只需下载新版 **`openwrt-qualcommax-ipq50xx-h3c_rt3000-squashfs-sysupgrade.bin`**，直接在后台 **系统 -> 备份与升级 -> 刷写固件** 中上传升级即可，无需再次进入 U-Boot。

---

## 致谢

- [FanchmWrt](https://github.com) 提供的源码底座
- [FlyFish-go/H3C-RT3000-Product-R1](https://github.com) 提供的 H3C RT3000 HW-B 硬件引脚与分区定义参考
