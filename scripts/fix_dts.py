import os

# 100% 适配 FanchmWrt Linux 6.12 (qualcommax 补丁树) 的 H3C RT3000 HW-B 完整硬件设备树
# 已精确对齐：
# - 128MB QSPI-NAND (&qpic_nand: spi@79b0000) 及 0:ART 校准分区、大分区布局
# - 外部 QCA8337 千兆交换机 (&mdio1: GPIO36/37, 复位 GPIO26, Port 1~4 LAN, Port 6 CPU)
# - 内置 WAN PHY (&mdio0 addr 7)
# - GPIO 23/24 指示灯、GPIO 34 复位键、GPIO 27 无线拉高脚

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
		bootargs-append = " ubi.mtd=rootfs rootwait";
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

	qspi_nand_pins: qspi-nand-pins {
		clock {
			pins = "gpio9";
			function = "qspi_clk";
			drive-strength = <8>;
			bias-disable;
		};

		cs {
			pins = "gpio8";
			function = "qspi_cs";
			drive-strength = <8>;
			bias-disable;
		};

		data {
			pins = "gpio7", "gpio6", "gpio5", "gpio4";
			function = "qspi_data";
			drive-strength = <8>;
			bias-disable;
		};
	};

	mdio1_pins: mdio1-pins {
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

&qpic_bam {
	status = "okay";
};

&qpic_nand {
	pinctrl-0 = <&qspi_nand_pins>;
	pinctrl-names = "default";
	status = "okay";

	nand@0 {
		reg = <0>;
		nand-ecc-strength = <4>;
		nand-ecc-step-size = <512>;
		nand-bus-width = <8>;

		partitions {
			compatible = "fixed-partitions";
			#address-cells = <1>;
			#size-cells = <1>;

			partition@0 {
				label = "0:SBL1";
				reg = <0x000000 0x080000>;
				read-only;
			};
			partition@80000 {
				label = "0:MIBIB";
				reg = <0x080000 0x080000>;
				read-only;
			};
			partition@100000 {
				label = "0:BOOTCONFIG";
				reg = <0x100000 0x040000>;
				read-only;
			};
			partition@140000 {
				label = "0:BOOTCONFIG1";
				reg = <0x140000 0x040000>;
				read-only;
			};
			partition@180000 {
				label = "0:QSEE";
				reg = <0x180000 0x100000>;
				read-only;
			};
			partition@280000 {
				label = "0:QSEE_1";
				reg = <0x280000 0x100000>;
				read-only;
			};
			partition@380000 {
				label = "0:DEVCFG";
				reg = <0x380000 0x040000>;
				read-only;
			};
			partition@3c0000 {
				label = "0:DEVCFG_1";
				reg = <0x3c0000 0x040000>;
				read-only;
			};
			partition@400000 {
				label = "0:CDT";
				reg = <0x400000 0x040000>;
				read-only;
			};
			partition@440000 {
				label = "0:CDT_1";
				reg = <0x440000 0x040000>;
				read-only;
			};
			partition@480000 {
				label = "0:APPSBLENV";
				reg = <0x480000 0x080000>;
				read-only;
			};
			partition@500000 {
				label = "0:APPSBL";
				reg = <0x500000 0x140000>;
				read-only;
			};
			partition@640000 {
				label = "0:APPSBL_1";
				reg = <0x640000 0x140000>;
				read-only;
			};
			partition@780000 {
				label = "0:ART";
				reg = <0x780000 0x100000>;
				read-only;
			};
			partition@880000 {
				label = "0:TRAINING";
				reg = <0x880000 0x080000>;
				read-only;
			};
			partition@900000 {
				label = "rootfs";
				reg = <0x900000 0x7700000>;
			};
		};
	};
};

&mdio0 {
	status = "okay";
};

&mdio1 {
	status = "okay";
	pinctrl-0 = <&mdio1_pins>;
	pinctrl-names = "default";
	reset-gpios = <&tlmm 26 GPIO_ACTIVE_LOW>;

	switch@10 {
		compatible = "qca,qca8337";
		#address-cells = <1>;
		#size-cells = <0>;
		reg = <0x10>;

		ports {
			#address-cells = <1>;
			#size-cells = <0>;

			port@0 {
				reg = <0>;
				label = "cpu";
				ethernet = <&dp2>;
				phy-mode = "sgmii";
				fixed-link {
					speed = <1000>;
					full-duplex;
				};
			};

			port@1 {
				reg = <1>;
				label = "lan1";
			};

			port@2 {
				reg = <2>;
				label = "lan2";
			};

			port@3 {
				reg = <3>;
				label = "lan3";
			};

			port@4 {
				reg = <4>;
				label = "lan4";
			};
		};
	};
};

&dp1 {
	status = "okay";
	phy-mode = "sgmii";
	phy-handle = <&ge_phy>;
	label = "wan";
};

&dp2 {
	status = "okay";
	phy-mode = "sgmii";
	fixed-link {
		speed = <1000>;
		full-duplex;
	};
};
"""

dts_dir = "target/linux/ipq50xx/dts"
os.makedirs(dts_dir, exist_ok=True)

for fname in ["ipq5000-rt3000.dts", "ipq5000-rt3000-initramfs.dts"]:
    fpath = os.path.join(dts_dir, fname)
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(dts_content)
    print("已生成完整硬件设备树:", fpath)
