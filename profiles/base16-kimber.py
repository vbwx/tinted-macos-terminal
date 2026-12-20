#!/usr/bin/python3
# Kimber for macOS Terminal
# License: MIT
# Scheme author: Mishka Nguyen (https://github.com/akhsiM)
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
    "ANSIBlackColor": "0.19215686 0.19215686 0.19215686",
    "ANSIRedColor": "0.78431373 0.54901961 0.54901961",
    "ANSIGreenColor": "0.60000000 0.78431373 0.60000000",
    "ANSIYellowColor": "0.84705882 0.70980392 0.42745098",
    "ANSIBlueColor": "0.32549020 0.48627451 0.61176471",
    "ANSIMagentaColor": "0.52549020 0.79215686 0.80392157",
    "ANSICyanColor": "0.47058824 0.70588235 0.70588235",
    "ANSIWhiteColor": "0.76470588 0.76470588 0.70588235",
    "ANSIBrightBlackColor": "0.39215686 0.27450980 0.27450980",
    "ANSIBrightRedColor": "0.78431373 0.54901961 0.54901961",
    "ANSIBrightGreenColor": "0.60000000 0.78431373 0.60000000",
    "ANSIBrightYellowColor": "0.84705882 0.70980392 0.42745098",
    "ANSIBrightBlueColor": "0.32549020 0.48627451 0.61176471",
    "ANSIBrightMagentaColor": "0.52549020 0.79215686 0.80392157",
    "ANSIBrightCyanColor": "0.47058824 0.70588235 0.70588235",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 0.90196078",
    "BackgroundColor": "0.13333333 0.13333333 0.13333333",
    "TextColor": "0.87058824 0.87058824 0.90588235",
    "TextBoldColor": "0.87058824 0.87058824 0.90588235",
    "CursorColor": "0.87058824 0.87058824 0.90588235",
    "SelectionColor": "0.33333333 0.36470588 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Kimber"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Kimber.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
