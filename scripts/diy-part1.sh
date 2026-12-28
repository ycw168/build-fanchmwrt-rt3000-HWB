#!/bin/bash

# 1. 添加 PassWall2 官方软件包与依赖源
PW_PKG_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall-packages.git"
PW2_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall2.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default
echo "src-git passwall2 ${PW2_URL}" >> feeds.conf.default

# 2. 克隆 H3C RT3000 硬件仓库，提取专用的 H3C RT3000 HW-B 原厂射频 BDF 文件
SRC_URL="https://github.com""/FlyFish-go/H3C-RT3000-Product-R1.git"
git clone --depth=1 "$SRC_URL" /tmp/rt3000-src

cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/board-h3c_rt3000.ipq5018 package/firmware/ipq-wifi/
cp -f /tmp/rt3000-src/package/firmware/ipq-wifi/board-h3c_rt3000.qcn6122 package/firmware/ipq-wifi/

# 在 FanchmWrt 的 package/firmware/ipq-wifi/Makefile 中注册 h3c_rt3000 无线固件包
sed -i 's/ALLWIFIBOARDS:=/ALLWIFIBOARDS:= \\\n\th3c_rt3000/' package/firmware/ipq-wifi/Makefile
cat << 'WIFIEOF' >> package/firmware/ipq-wifi/Makefile

define Package/ipq-wifi-h3c_rt3000
  $(call Package/ipq-wifi-default)
  TITLE:=board-2.bin Overrides for H3C Magic RT3000 HW-B
  DEPENDS:=@TARGET_qualcommax_ipq50xx
endef

define Package/ipq-wifi-h3c_rt3000/install
	$(INSTALL_DIR) $(1)/lib/firmware/ath11k/IPQ5018/hw1.0
	$(INSTALL_DIR) $(1)/lib/firmware/ath11k/QCN6122/hw1.0
	$(INSTALL_DATA) ./board-h3c_rt3000.ipq5018 $(1)/lib/firmware/ath11k/IPQ5018/hw1.0/board-2.bin
	$(INSTALL_DATA) ./board-h3c_rt3000.qcn6122 $(1)/lib/firmware/ath11k/QCN6122/hw1.0/board-2.bin
endef

$(eval $(call BuildPackage,ipq-wifi-h3c_rt3000))
WIFIEOF

rm -rf /tmp/rt3000-src
