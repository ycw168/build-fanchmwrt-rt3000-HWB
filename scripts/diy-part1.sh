#!/bin/bash

# 1. 添加 PassWall2 官方软件包与依赖源
PW_PKG_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall-packages.git"
PW2_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall2.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default
echo "src-git passwall2 ${PW2_URL}" >> feeds.conf.default

# 2. 克隆 H3C RT3000 硬件仓库，直接将原厂专属射频 BDF 安装到 base-files 固件目录（零编译依赖，100% 命中）
SRC_URL="https://github.com""/FlyFish-go/H3C-RT3000-Product-R1.git"
git clone --depth=1 "$SRC_URL" /tmp/rt3000-src

mkdir -p target/linux/qualcommax/ipq50xx/base-files/lib/firmware/ath11k/IPQ5018/hw1.0
mkdir -p target/linux/qualcommax/ipq50xx/base-files/lib/firmware/ath11k/QCN6122/hw1.0

cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/board-h3c_rt3000.ipq5018 \
  target/linux/qualcommax/ipq50xx/base-files/lib/firmware/ath11k/IPQ5018/hw1.0/board-2.bin
cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/board-h3c_rt3000.qcn6122 \
  target/linux/qualcommax/ipq50xx/base-files/lib/firmware/ath11k/QCN6122/hw1.0/board-2.bin

rm -rf /tmp/rt3000-src
