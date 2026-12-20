#!/usr/bin/python3
# Wombat for macOS Terminal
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
    "ANSIRedColor": "1.00000000 0.37647059 0.35294118",
    "ANSIGreenColor": "0.69411765 0.90980392 0.41176471",
    "ANSIYellowColor": "0.64705882 0.78039216 1.00000000",
    "ANSIBlueColor": "0.36470588 0.66274510 0.96470588",
    "ANSIMagentaColor": "0.90980392 0.41568627 1.00000000",
    "ANSICyanColor": "0.50980392 1.00000000 0.96470588",
    "ANSIWhiteColor": "0.87058824 0.85098039 0.80784314",
    "ANSIBrightBlackColor": "0.36078431 0.35686275 0.34509804",
    "ANSIBrightRedColor": "0.96078431 0.54509804 0.49803922",
    "ANSIBrightGreenColor": "0.86274510 0.97254902 0.56078431",
    "ANSIBrightYellowColor": "0.93333333 0.89803922 0.69803922",
    "ANSIBrightBlueColor": "0.64705882 0.78039216 1.00000000",
    "ANSIBrightMagentaColor": "0.86666667 0.66666667 1.00000000",
    "ANSIBrightCyanColor": "0.71372549 1.00000000 0.97647059",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 0.99607843",
    "BackgroundColor": "0.09019608 0.09019608 0.09019608",
    "TextColor": "0.69803922 0.68627451 0.65098039",
    "TextBoldColor": "0.69803922 0.68627451 0.65098039",
    "CursorColor": "0.69803922 0.68627451 0.65098039",
    "SelectionColor": "0.19215686 0.19215686 0.19215686"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Wombat"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Wombat.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
