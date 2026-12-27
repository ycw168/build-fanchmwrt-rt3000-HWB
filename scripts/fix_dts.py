import glob
import os
import re

def remove_dts_block(text, label):
    pattern = re.compile(r'[ \t]*&' + re.escape(label) + r'\s*\{')
    while True:
        m = pattern.search(text)
        if not m:
            break
        start = m.start()
        brace_start = m.end() - 1
        depth = 0
        end = brace_start
        for i in range(brace_start, len(text)):
            if text[i] == '{':
                depth += 1
            elif text[i] == '}':
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
        while end < len(text) and text[end] in ' \t\r\n;':
            if text[end] == ';':
                end += 1
                break
            end += 1
        text = text[:start] + f"/* removed &{label} */\n" + text[end:]
    return text

bad_labels = [
    "tmc_etr", "tnc_ctr", "qpic_bam", "mdio0", "mdio1",
    "q6v5_wcss", "wifi0", "wifi1", "wifi2", "wifi3",
    "tsens", "ess_instance", "nss_crypto", "leds_gpio",
    "pwm", "pcie0", "pcie0_phy", "usb3", "usb3_phy"
]

files = glob.glob("target/linux/ipq50xx/**/ipq5000-rt3000*.dts*", recursive=True)
print("找到待处理的设备树文件:", files)

for path in files:
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
        # 将旧版 &nand 节点映射为主线 Linux 6.12 ipq5018.dtsi 的标准 &qpic_nand 节点
        text = re.sub(r'([ \t]*)&nand\s*\{', r'\1&qpic_nand {', text)
        for lbl in bad_labels:
            text = remove_dts_block(text, lbl)
        lines = text.splitlines()
        cleaned_lines = []
        for line in lines:
            if any(f"&{lbl}" in line for lbl in bad_labels) and not line.strip().startswith("/*"):
                cleaned_lines.append(f"/* skipped ref: {line.strip()} */")
            else:
                cleaned_lines.append(line)
        final_text = "\n".join(cleaned_lines) + "\n"
        with open(path, "w", encoding="utf-8") as f:
            f.write(final_text)
        print("已映射并清洗:", path)
