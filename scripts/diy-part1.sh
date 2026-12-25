#!/bin/bash

# 1. 克隆已适配 H3C RT3000 的开源仓库作为硬件底座参考
SRC_URL="https://github.com""/FlyFish-go/H3C-RT3000-Product-R1.git"
git clone --depth=1 "$SRC_URL" /tmp/rt3000-src

# 2. 复制 ipq50xx 平台目标目录（包含内核配置、DTS 设备树与补丁）
rm -rf target/linux/ipq50xx
cp -r /tmp/rt3000-src/target/linux/ipq50xx target/linux/

# 3. 复制 BDF 无线校准固件封装规则（若存在）
if [ -d "/tmp/rt3000-src/package/firmware/ipq-wifi" ]; then
    cp -rn /tmp/rt3000-src/package/firmware/ipq-wifi/* package/firmware/ipq-wifi/ 2>/dev/null || true
fi

# 4. 清理临时目录
rm -rf /tmp/rt3000-src
