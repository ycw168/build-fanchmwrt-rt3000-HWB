#!/bin/bash

# 1. 添加 PassWall2 官方软件包与依赖源
PW_PKG_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall-packages.git"
PW2_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall2.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default
echo "src-git passwall2 ${PW2_URL}" >> feeds.conf.default

# 2. 获取主线内核专用 H3C RT3000 HW-B (h3c_magic-rc3000-v1) 射频 BDF 并注册为软件包
SRC_URL="https://github.com""/FlyFish-go/H3C-Magic-NSS.git"
git clone --depth=1 -b h3c-magic "$SRC_URL" /tmp/rt3000-src

mkdir -p package/firmware/ipq-wifi/files
cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/files/board-h3c_magic-rc3000-v1.ipq5018 package/firmware/ipq-wifi/files/
cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/files/board-h3c_magic-rc3000-v1.qcn6122 package/firmware/ipq-wifi/files/

rm -rf /tmp/rt3000-src

# 将 h3c_magic-rc3000-v1 注册进 OpenWrt 主线 ipq-wifi Makefile
if ! grep -q "h3c_magic-rc3000-v1" package/firmware/ipq-wifi/Makefile; then
    sed -i 's/ALLWIFIBOARDS:=/ALLWIFIBOARDS:=h3c_magic-rc3000-v1 /g' package/firmware/ipq-wifi/Makefile
    cat << 'EOF' >> package/firmware/ipq-wifi/Makefile

$(eval $(call generate-ipq-wifi-package,h3c_magic-rc3000-v1,H3C Magic RC3000 v1 / RT3000 HW-B))
EOF
fi
