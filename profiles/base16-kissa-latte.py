#!/usr/bin/python3
# Kissa Latte for macOS Terminal
# License: MIT
# Scheme author: rwendell (https://github.com/rwendell/kissa)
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
    "ANSIBlackColor": "0.90980392 0.90588235 0.89019608",
    "ANSIRedColor": "0.61960784 0.24313725 0.24313725",
    "ANSIGreenColor": "0.21960784 0.43921569 0.31372549",
    "ANSIYellowColor": "0.49019608 0.40784314 0.12549020",
    "ANSIBlueColor": "0.20392157 0.40784314 0.65882353",
    "ANSIMagentaColor": "0.39215686 0.21960784 0.62745098",
    "ANSICyanColor": "0.15686275 0.43921569 0.43921569",
    "ANSIWhiteColor": "0.43137255 0.39215686 0.34901961",
    "ANSIBrightBlackColor": "0.56862745 0.53333333 0.49019608",
    "ANSIBrightRedColor": "0.61960784 0.24313725 0.24313725",
    "ANSIBrightGreenColor": "0.21960784 0.43921569 0.31372549",
    "ANSIBrightYellowColor": "0.49019608 0.40784314 0.12549020",
    "ANSIBrightBlueColor": "0.20392157 0.40784314 0.65882353",
    "ANSIBrightMagentaColor": "0.39215686 0.21960784 0.62745098",
    "ANSIBrightCyanColor": "0.15686275 0.43921569 0.43921569",
    "ANSIBrightWhiteColor": "0.99607843 0.98823529 0.98039216",
    "BackgroundColor": "0.96078431 0.95686275 0.94117647",
    "TextColor": "0.12156863 0.10980392 0.08627451",
    "TextBoldColor": "0.12156863 0.10980392 0.08627451",
    "CursorColor": "0.12156863 0.10980392 0.08627451",
    "SelectionColor": "0.83529412 0.82352941 0.79607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Kissa Latte"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Kissa Latte.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
