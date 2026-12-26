import glob
import os
import re

def remove_dts_block(text, label):
    # 匹配任何缩进下的 &label { ... }; 块（支持跨行与嵌套花括号）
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
    "tnc_ctr", "qpic_bam", "nand", "mdio0", "mdio1",
    "q6v5_wcss", "wifi0", "wifi1", "wifi2", "wifi3",
    "tsens", "ess_instance", "nss_crypto", "leds_gpio",
    "pwm", "qpic_nand", "pcie0", "pcie0_phy", "usb3", "usb3_phy"
]

files = glob.glob("target/linux/ipq50xx/**/ipq5000-rt3000*.dts*", recursive=True)
print("找到待处理的设备树文件:", files)

for path in files:
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
        for lbl in bad_labels:
            text = remove_dts_block(text, lbl)
        # 移除残留的无效 phandle 属性引用（如 clocks = <&tnc_ctr ...>;）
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
        print(f"=== 清洗后的 {path} 第 80~120 行预览 ===")
        for idx, l in enumerate(cleaned_lines[79:120], start=80):
            print(f"{idx}: {l}")
