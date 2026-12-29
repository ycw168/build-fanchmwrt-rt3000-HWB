#!/bin/bash

# 1. 添加 PassWall2 官方软件包与依赖源
PW_PKG_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall-packages.git"
PW2_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall2.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default
echo "src-git passwall2 ${PW2_URL}" >> feeds.conf.default

# 2. 直接同步 FlyFish-go/H3C-Magic-NSS 的完整 ipq-wifi 包（自带完整 Makefile 与主线 BDF）
SRC_URL="https://github.com""/FlyFish-go/H3C-Magic-NSS.git"
git clone --depth=1 -b h3c-magic "$SRC_URL" /tmp/rt3000-src

rm -rf package/firmware/ipq-wifi
cp -rf /tmp/rt3000-src/package/firmware/ipq-wifi package/firmware/

rm -rf /tmp/rt3000-src
