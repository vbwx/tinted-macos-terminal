#!/usr/bin/python3
# Arthur for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.23921569 0.20784314 0.16470588",
    "ANSIRedColor": "0.80392157 0.36078431 0.36078431",
    "ANSIGreenColor": "0.52549020 0.68627451 0.50196078",
    "ANSIYellowColor": "0.52941176 0.80784314 0.92156863",
    "ANSIBlueColor": "0.39215686 0.58431373 0.92941176",
    "ANSIMagentaColor": "0.87058824 0.72156863 0.52941176",
    "ANSICyanColor": "0.69019608 0.76862745 0.87058824",
    "ANSIWhiteColor": "0.73333333 0.66666667 0.60000000",
    "ANSIBrightBlackColor": "0.43137255 0.36470588 0.34901961",
    "ANSIBrightRedColor": "0.80000000 0.33333333 0.20000000",
    "ANSIBrightGreenColor": "0.53333333 0.66666667 0.13333333",
    "ANSIBrightYellowColor": "1.00000000 0.65490196 0.36470588",
    "ANSIBrightBlueColor": "0.52941176 0.80784314 0.92156863",
    "ANSIBrightMagentaColor": "0.60000000 0.40000000 0.00000000",
    "ANSIBrightCyanColor": "0.69019608 0.76862745 0.87058824",
    "ANSIBrightWhiteColor": "0.86666667 0.80000000 0.73333333",
    "BackgroundColor": "0.10980392 0.10980392 0.10980392",
    "TextColor": "0.63137255 0.56470588 0.51372549",
    "TextBoldColor": "0.63137255 0.56470588 0.51372549",
    "CursorColor": "0.63137255 0.56470588 0.51372549",
    "SelectionColor": "0.33333333 0.26666667 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Arthur"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Arthur.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
