#!/bin/bash

# 1. 添加 PassWall 依赖组件官方源（已验证可正常拉取 sing-box / chinadns-ng 等）
PW_PKG_URL="https://github.com""/xiaorouji/openwrt-passwall-packages.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default

# 2. 克隆 H3C RT3000 硬件基准与内置 PassWall 插件
SRC_URL="https://github.com""/FlyFish-go/H3C-RT3000-Product-R1.git"
git clone --depth=1 "$SRC_URL" /tmp/rt3000-src

rm -rf target/linux/ipq50xx
cp -r /tmp/rt3000-src/target/linux/ipq50xx target/linux/

if [ -d "/tmp/rt3000-src/package/firmware/ipq-wifi" ]; then
    cp -rn /tmp/rt3000-src/package/firmware/ipq-wifi/* package/firmware/ipq-wifi/ 2>/dev/null || true
fi

if [ -d "/tmp/rt3000-src/package/rt3000-extra/h3c-passwall" ]; then
    cp -r /tmp/rt3000-src/package/rt3000-extra/h3c-passwall package/luci-app-passwall
fi

rm -rf /tmp/rt3000-src
