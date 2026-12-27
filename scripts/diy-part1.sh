#!/bin/bash

# 1. 添加 PassWall 依赖组件官方源（提供 sing-box / chinadns-ng 等核心）
PW_PKG_URL="https://github.com""/xiaorouji/openwrt-passwall-packages.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default

# 2. 克隆 H3C RT3000 参考仓库，仅提取其内置 PassWall 插件和无线 BDF 校准规则
SRC_URL="https://github.com""/FlyFish-go/H3C-RT3000-Product-R1.git"
git clone --depth=1 "$SRC_URL" /tmp/rt3000-src

if [ -d "/tmp/rt3000-src/package/rt3000-extra/h3c-passwall" ]; then
    cp -r /tmp/rt3000-src/package/rt3000-extra/h3c-passwall package/luci-app-passwall
fi

if [ -d "/tmp/rt3000-src/package/firmware/ipq-wifi" ]; then
    cp -rn /tmp/rt3000-src/package/firmware/ipq-wifi/* package/firmware/ipq-wifi/ 2>/dev/null || true
fi

rm -rf /tmp/rt3000-src
