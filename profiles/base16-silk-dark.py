#!/usr/bin/python3
# Silk Dark for macOS Terminal
# License: MIT
# Scheme author: Gabriel Fontes (https://github.com/Misterio77)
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
    "ANSIBlackColor": "0.11372549 0.28627451 0.30588235",
    "ANSIRedColor": "0.98431373 0.41176471 0.32549020",
    "ANSIGreenColor": "0.45098039 0.84705882 0.67843137",
    "ANSIYellowColor": "0.98823529 0.89019608 0.50196078",
    "ANSIBlueColor": "0.27450980 0.74117647 0.86666667",
    "ANSIMagentaColor": "0.45882353 0.41960784 0.54117647",
    "ANSICyanColor": "0.24705882 0.69803922 0.72549020",
    "ANSIWhiteColor": "0.79607843 0.94901961 0.96862745",
    "ANSIBrightBlackColor": "0.34509804 0.43921569 0.45098039",
    "ANSIBrightRedColor": "0.98431373 0.41176471 0.32549020",
    "ANSIBrightGreenColor": "0.45098039 0.84705882 0.67843137",
    "ANSIBrightYellowColor": "0.98823529 0.89019608 0.50196078",
    "ANSIBrightBlueColor": "0.27450980 0.74117647 0.86666667",
    "ANSIBrightMagentaColor": "0.45882353 0.41960784 0.54117647",
    "ANSIBrightCyanColor": "0.24705882 0.69803922 0.72549020",
    "ANSIBrightWhiteColor": "0.82352941 0.98039216 1.00000000",
    "BackgroundColor": "0.05490196 0.23529412 0.27450980",
    "TextColor": "0.78039216 0.85882353 0.86666667",
    "TextBoldColor": "0.78039216 0.85882353 0.86666667",
    "CursorColor": "0.78039216 0.85882353 0.86666667",
    "SelectionColor": "0.16470588 0.31372549 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Silk Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Silk Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
