#!/bin/bash

# 1. 添加 PassWall 官方软件源到 FanchmWrt
PW_URL="https://github.com""/xiaorouji/openwrt-passwall.git"
PW_PKG_URL="https://github.com""/xiaorouji/openwrt-passwall-packages.git"
echo "src-git passwall_packages ${PW_PKG_URL};main" >> feeds.conf.default
echo "src-git passwall ${PW_URL};main" >> feeds.conf.default

# 2. 克隆 H3C RT3000 硬件基准与 BDF 无线校准规则
SRC_URL="https://github.com""/FlyFish-go/H3C-RT3000-Product-R1.git"
git clone --depth=1 "$SRC_URL" /tmp/rt3000-src

rm -rf target/linux/ipq50xx
cp -r /tmp/rt3000-src/target/linux/ipq50xx target/linux/

if [ -d "/tmp/rt3000-src/package/firmware/ipq-wifi" ]; then
    cp -rn /tmp/rt3000-src/package/firmware/ipq-wifi/* package/firmware/ipq-wifi/ 2>/dev/null || true
fi

# 3. 克隆社区主线内核 IPQ50xx 以太网驱动仓库（robimarko/openwrt ipq50xx 主线适配源）
MAINLINE_IPQ_URL="https://github.com""/robimarko/openwrt.git"
git clone --depth=1 -b ipq50xx "$MAINLINE_IPQ_URL" /tmp/ipq50xx-mainline || true

if [ -d "/tmp/ipq50xx-mainline/target/linux/ipq50xx" ]; then
    echo "=== 成功拉取主线 IPQ50xx 驱动库，合并以太网与时钟补丁 ==="
    rm -rf target/linux/ipq50xx/patches*
    cp -rn /tmp/ipq50xx-mainline/target/linux/ipq50xx/patches* target/linux/ipq50xx/ 2>/dev/null || true
    cp -rn /tmp/ipq50xx-mainline/target/linux/ipq50xx/files* target/linux/ipq50xx/ 2>/dev/null || true
fi

rm -rf /tmp/rt3000-src /tmp/ipq50xx-mainline
