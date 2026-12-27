#!/bin/bash

# 1. 添加 PassWall2 官方软件包与依赖源（使用官方迁移后的新仓库地址）
PW_PKG_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall-packages.git"
PW2_URL="https://github.com""/Openwrt-Passwall/openwrt-passwall2.git"
echo "src-git passwall_packages ${PW_PKG_URL}" >> feeds.conf.default
echo "src-git passwall2 ${PW2_URL}" >> feeds.conf.default
