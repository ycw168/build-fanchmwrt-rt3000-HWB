import os

# 针对 H3C RT3000 HW-B (IPQ5000 + 外部 QCA8337 千兆交换机) 的主线设备树
# 硬件接线映射依据原厂提取数据：
# - 外部 QCA8337 复位脚: GPIO 26
# - MDIO 总线引脚: GPIO 36 (MDC), GPIO 37 (MDIO)
# - QCA8337 Port 6 (SGMII) <-> CPU MAC1 (LAN 交换矩阵)
# - QCA8337 Port 1~4 <-> LAN1~LAN4 (PHY 0~3)
# - CPU MAC0 (内置 GE PHY addr 7) <-> WAN 口

dts_content = """// SPDX-License-Identifier: GPL-2.0-or-later OR MIT
/dts-v1/;

#include "../../../arm64/boot/dts/qcom/ipq5018.dtsi"
#include <dt-bindings/gpio/gpio.h>
#include <dt-bindings/input/linux-event-codes.h>

/ {
	model = "H3C Magic RT3000 HW-B";
	compatible = "h3c,rt3000", "qcom,ipq5018";

	aliases {
		serial0 = &blsp1_uart1;
		led-boot = &led_system_green;
		led-running = &led_system_green;
		led-failsafe = &led_system_red;
		led-upgrade = &led_system_red;
	};

	chosen {
		stdout-path = "serial0:115200n8";
		bootargs-append = " rootwait";
	};

	memory@40000000 {
		device_type = "memory";
		reg = <0x0 0x40000000 0x0 0x10000000>;
	};

	leds {
		compatible = "gpio-leds";

		led_system_green: system-green {
			label = "green:system";
			gpios = <&tlmm 24 GPIO_ACTIVE_HIGH>;
			default-state = "on";
		};

		led_system_red: system-red {
			label = "red:system";
			gpios = <&tlmm 23 GPIO_ACTIVE_HIGH>;
			default-state = "off";
		};
	};

	gpio-keys {
		compatible = "gpio-keys";
		pinctrl-0 = <&button_pins>;
		pinctrl-names = "default";

		reset {
			label = "reset";
			gpios = <&tlmm 34 GPIO_ACTIVE_LOW>;
			linux,code = <KEY_RESTART>;
		};

		wps {
			label = "wps";
			gpios = <&tlmm 38 GPIO_ACTIVE_LOW>;
			linux,code = <KEY_WPS_BUTTON>;
		};
	};
};

&tlmm {
	button_pins: button-pins {
		gpio27-pullup {
			pins = "gpio27";
			function = "gpio";
			drive-strength = <8>;
			bias-pull-up;
		};

		button-reset {
			pins = "gpio34";
			function = "gpio";
			drive-strength = <8>;
			bias-pull-up;
		};

		button-wps {
			pins = "gpio38";
			function = "gpio";
			drive-strength = <8>;
			bias-pull-up;
		};
	};

	mdio_pins: mdio-pins {
		mdc {
			pins = "gpio36";
			function = "mdc";
			drive-strength = <8>;
			bias-pull-up;
		};

		mdio {
			pins = "gpio37";
			function = "mdio";
			drive-strength = <8>;
			bias-pull-up;
		};
	};
};

&blsp1_uart1 {
	status = "okay";
};
"""

dts_dir = "target/linux/ipq50xx/dts"
os.makedirs(dts_dir, exist_ok=True)

for fname in ["ipq5000-rt3000.dts", "ipq5000-rt3000-initramfs.dts"]:
    fpath = os.path.join(dts_dir, fname)
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(dts_content)
    print("已生成基础设备树:", fpath)
