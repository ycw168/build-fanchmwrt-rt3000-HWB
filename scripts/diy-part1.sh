#!/bin/bash

# 1. 克隆基于主线内核架构的 ipq50xx 适配仓库（包含 H3C RT3000 支持，不依赖已失效的 QSDK 5.4 仓库）
SRC_URL="https://github.com""/hzyitc/openwrt-redmi-ax3000.git"
git clone --depth=1 -b ipq50xx "$SRC_URL" /tmp/rt3000-src

# 2. 复制主线风格的 ipq50xx 平台目录
rm -rf target/linux/ipq50xx
cp -r /tmp/rt3000-src/target/linux/ipq50xx target/linux/

# 3. 复制对应的 ath11k / ipq-wifi 固件规则（若存在）
if [ -d "/tmp/rt3000-src/package/firmware/ipq-wifi" ]; then
    cp -rn /tmp/rt3000-src/package/firmware/ipq-wifi/* package/firmware/ipq-wifi/ 2>/dev/null || true
fi

# 4. 清理临时目录
rm -rf /tmp/rt3000-src
