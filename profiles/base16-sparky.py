#!/usr/bin/python3
# Sparky for macOS Terminal
# License: MIT
# Scheme author: Leila Sother (https://github.com/mixcoac)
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
    "ANSIBlackColor": "0.00000000 0.19215686 0.23529412",
    "ANSIRedColor": "1.00000000 0.34509804 0.36470588",
    "ANSIGreenColor": "0.47058824 0.83921569 0.29411765",
    "ANSIYellowColor": "0.98431373 0.86666667 0.25098039",
    "ANSIBlueColor": "0.27450980 0.59607843 0.79607843",
    "ANSIMagentaColor": "0.83529412 0.61960784 0.84313725",
    "ANSICyanColor": "0.17647059 0.80000000 0.82745098",
    "ANSIWhiteColor": "0.96078431 0.96078431 0.94509804",
    "ANSIBrightBlackColor": "0.00000000 0.23137255 0.28627451",
    "ANSIBrightRedColor": "1.00000000 0.34509804 0.36470588",
    "ANSIBrightGreenColor": "0.47058824 0.83921569 0.29411765",
    "ANSIBrightYellowColor": "0.98431373 0.86666667 0.25098039",
    "ANSIBrightBlueColor": "0.27450980 0.59607843 0.79607843",
    "ANSIBrightMagentaColor": "0.83529412 0.61960784 0.84313725",
    "ANSIBrightCyanColor": "0.17647059 0.80000000 0.82745098",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.02745098 0.16862745 0.19215686",
    "TextColor": "0.95686275 0.96078431 0.94117647",
    "TextBoldColor": "0.95686275 0.96078431 0.94117647",
    "CursorColor": "0.95686275 0.96078431 0.94117647",
    "SelectionColor": "0.00000000 0.23529412 0.27450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sparky"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sparky.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
