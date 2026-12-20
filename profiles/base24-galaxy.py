#!/usr/bin/python3
# Galaxy for macOS Terminal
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.97647059 0.33333333 0.37254902",
    "ANSIGreenColor": "0.12549020 0.68627451 0.53725490",
    "ANSIYellowColor": "0.99215686 0.94117647 0.16078431",
    "ANSIBlueColor": "0.34509804 0.61176471 0.96078431",
    "ANSIMagentaColor": "0.57647059 0.30196078 0.58431373",
    "ANSICyanColor": "0.11764706 0.61960784 0.90196078",
    "ANSIWhiteColor": "0.73333333 0.73333333 0.73333333",
    "ANSIBrightBlackColor": "0.43137255 0.43137255 0.43137255",
    "ANSIBrightRedColor": "0.98039216 0.54509804 0.55686275",
    "ANSIBrightGreenColor": "0.20392157 0.73333333 0.60000000",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.33333333",
    "ANSIBrightBlueColor": "0.34509804 0.61176471 0.96078431",
    "ANSIBrightMagentaColor": "0.90588235 0.33333333 0.59607843",
    "ANSIBrightCyanColor": "0.22352941 0.47058824 0.73333333",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.10980392 0.15686275 0.21176471",
    "TextColor": "0.63137255 0.63137255 0.63137255",
    "TextBoldColor": "0.63137255 0.63137255 0.63137255",
    "CursorColor": "0.63137255 0.63137255 0.63137255",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Galaxy"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Galaxy.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
