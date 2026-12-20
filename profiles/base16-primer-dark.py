#!/usr/bin/python3
# Primer Dark for macOS Terminal
# License: MIT
# Scheme author: Jimmy Lin
# Scheme system: base16
# Template author: vbwx (https://github.com/vbwx)

import plistlib, sys, os

def color_plist(color):
    plist = {
        "$archiver": "NSKeyedArchiver",
        "$objects": [
            "$null",
            {
                "$class": plistlib.UID(2),
                "NSColorSpace": 2,
                "NSRGB": color.encode("ascii") + b"\0"
            },
            {
                "$classes": ["NSColor", "NSObject"],
                "$classname": "NSColor"
            }
        ],
        "$top": {
            "root": plistlib.UID(1),
        },
        "$version": 100000
    }
    return plistlib.dumps(plist, fmt=plistlib.FMT_BINARY)

path = os.path.dirname(os.path.abspath(__file__))
template_path = os.path.normpath(path + "/../templates")
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base16")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.12941176 0.14901961 0.17647059",
    "ANSIRedColor": "1.00000000 0.48235294 0.44705882",
    "ANSIGreenColor": "0.24705882 0.72549020 0.31372549",
    "ANSIYellowColor": "0.82352941 0.60000000 0.13333333",
    "ANSIBlueColor": "0.34509804 0.65098039 1.00000000",
    "ANSIMagentaColor": "0.96862745 0.47058824 0.72941176",
    "ANSICyanColor": "0.64705882 0.83921569 1.00000000",
    "ANSIWhiteColor": "0.78823529 0.81960784 0.85098039",
    "ANSIBrightBlackColor": "0.28235294 0.30980392 0.34509804",
    "ANSIBrightRedColor": "1.00000000 0.48235294 0.44705882",
    "ANSIBrightGreenColor": "0.24705882 0.72549020 0.31372549",
    "ANSIBrightYellowColor": "0.82352941 0.60000000 0.13333333",
    "ANSIBrightBlueColor": "0.34509804 0.65098039 1.00000000",
    "ANSIBrightMagentaColor": "0.96862745 0.47058824 0.72941176",
    "ANSIBrightCyanColor": "0.64705882 0.83921569 1.00000000",
    "ANSIBrightWhiteColor": "0.94117647 0.96470588 0.98823529",
    "BackgroundColor": "0.00392157 0.01568627 0.03529412",
    "TextColor": "0.69411765 0.72941176 0.76862745",
    "TextBoldColor": "0.69411765 0.72941176 0.76862745",
    "CursorColor": "0.69411765 0.72941176 0.76862745",
    "SelectionColor": "0.18823529 0.21176471 0.23921569"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Primer Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Primer Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
