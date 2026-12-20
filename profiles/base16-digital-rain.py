#!/usr/bin/python3
# Digital Rain for macOS Terminal
# License: MIT
# Scheme author: Nathan Byrd (https://github.com/cognitivegears)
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
    "ANSIBlackColor": "0.29019608 0.50196078 0.42352941",
    "ANSIRedColor": "0.78431373 0.35294118 0.27450980",
    "ANSIGreenColor": "0.39215686 0.78431373 0.23529412",
    "ANSIYellowColor": "0.65098039 0.47843137 0.31372549",
    "ANSIBlueColor": "0.32941176 0.50980392 0.68627451",
    "ANSIMagentaColor": "0.58039216 0.44705882 0.70588235",
    "ANSICyanColor": "0.27450980 0.54901961 0.47058824",
    "ANSIWhiteColor": "0.76862745 0.80784314 0.76862745",
    "ANSIBrightBlackColor": "0.48627451 0.55294118 0.48627451",
    "ANSIBrightRedColor": "0.78431373 0.35294118 0.27450980",
    "ANSIBrightGreenColor": "0.39215686 0.78431373 0.23529412",
    "ANSIBrightYellowColor": "0.65098039 0.47843137 0.31372549",
    "ANSIBrightBlueColor": "0.32941176 0.50980392 0.68627451",
    "ANSIBrightMagentaColor": "0.58039216 0.44705882 0.70588235",
    "ANSIBrightCyanColor": "0.27450980 0.54901961 0.47058824",
    "ANSIBrightWhiteColor": "0.84705882 0.88627451 0.86274510",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.00000000 1.00000000 0.00000000",
    "TextBoldColor": "0.00000000 1.00000000 0.00000000",
    "CursorColor": "0.00000000 1.00000000 0.00000000",
    "SelectionColor": "0.29019608 0.55294118 0.49411765"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Digital Rain"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Digital Rain.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
