#!/bin/bash

# 1. 添加 PassWall2 官方软件包与依赖源
PW_PKG_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall-packages.git"
PW2_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall2.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default
echo "src-git passwall2 ${PW2_URL}" >> feeds.conf.default

# 2. 获取 H3C RT3000 专用射频 BDF 并注册为标准 ipq-wifi-h3c_rt3000 软件包
SRC_URL="https://github.com""/FlyFish-go/H3C-RT3000-Product-R1.git"
git clone --depth=1 "$SRC_URL" /tmp/rt3000-src

mkdir -p package/firmware/ipq-wifi
cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/board-h3c_rt3000.ipq5018 package/firmware/ipq-wifi/
cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/board-h3c_rt3000.qcn6122 package/firmware/ipq-wifi/

rm -rf /tmp/rt3000-src

# 将 h3c_rt3000 注册进 OpenWrt 主线 ipq-wifi Makefile
if ! grep -q "h3c_rt3000" package/firmware/ipq-wifi/Makefile; then
    sed -i 's/ALLWIFIBOARDS:=/ALLWIFIBOARDS:=h3c_rt3000 /g' package/firmware/ipq-wifi/Makefile
    cat << 'EOF' >> package/firmware/ipq-wifi/Makefile

$(eval $(call generate-ipq-wifi-package,h3c_rt3000,H3C RT3000))
EOF
fi
