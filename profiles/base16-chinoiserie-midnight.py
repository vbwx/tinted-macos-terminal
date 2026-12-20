#!/usr/bin/python3
# Chinoiserie Midnight for macOS Terminal
# License: MIT
# Scheme author: Di Wang (https://cs.cmu.edu/~diw3)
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
    "ANSIBlackColor": "0.15686275 0.15686275 0.15686275",
    "ANSIRedColor": "0.92941176 0.35294118 0.33725490",
    "ANSIGreenColor": "0.68235294 0.72156863 0.19215686",
    "ANSIYellowColor": "0.98431373 0.72549020 0.34117647",
    "ANSIBlueColor": "0.50588235 0.63529412 0.63529412",
    "ANSIMagentaColor": "0.81176471 0.53725490 0.59215686",
    "ANSICyanColor": "0.53333333 0.71372549 0.55294118",
    "ANSIWhiteColor": "0.93333333 0.90588235 0.94901961",
    "ANSIBrightBlackColor": "0.56862745 0.50196078 0.44705882",
    "ANSIBrightRedColor": "0.92941176 0.35294118 0.33725490",
    "ANSIBrightGreenColor": "0.68235294 0.72156863 0.19215686",
    "ANSIBrightYellowColor": "0.98431373 0.72549020 0.34117647",
    "ANSIBrightBlueColor": "0.50588235 0.63529412 0.63529412",
    "ANSIBrightMagentaColor": "0.81176471 0.53725490 0.59215686",
    "ANSIBrightCyanColor": "0.53333333 0.71372549 0.55294118",
    "ANSIBrightWhiteColor": "1.00000000 0.99607843 0.97647059",
    "BackgroundColor": "0.11372549 0.11372549 0.11372549",
    "TextColor": "0.76862745 0.79607843 0.81176471",
    "TextBoldColor": "0.76862745 0.79607843 0.81176471",
    "CursorColor": "0.76862745 0.79607843 0.81176471",
    "SelectionColor": "0.21568627 0.21568627 0.21568627"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Chinoiserie Midnight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Chinoiserie Midnight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
