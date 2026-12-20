#!/usr/bin/python3
# Idle Toes for macOS Terminal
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
    "ANSIBlackColor": "0.19607843 0.19607843 0.19607843",
    "ANSIRedColor": "0.82352941 0.32156863 0.32156863",
    "ANSIGreenColor": "0.49803922 0.88235294 0.45098039",
    "ANSIYellowColor": "0.36862745 0.71764706 0.96862745",
    "ANSIBlueColor": "0.25098039 0.59607843 1.00000000",
    "ANSIMagentaColor": "0.96078431 0.49803922 1.00000000",
    "ANSICyanColor": "0.74509804 0.83921569 1.00000000",
    "ANSIWhiteColor": "0.93333333 0.93333333 0.92549020",
    "ANSIBrightBlackColor": "0.47450980 0.47450980 0.47450980",
    "ANSIBrightRedColor": "0.94117647 0.43921569 0.43921569",
    "ANSIBrightGreenColor": "0.61568627 1.00000000 0.56470588",
    "ANSIBrightYellowColor": "1.00000000 0.89411765 0.54509804",
    "ANSIBrightBlueColor": "0.36862745 0.71764706 0.96862745",
    "ANSIBrightMagentaColor": "1.00000000 0.61568627 1.00000000",
    "ANSIBrightCyanColor": "0.86274510 0.95686275 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.19607843 0.19607843 0.19607843",
    "TextColor": "0.78039216 0.78039216 0.77254902",
    "TextBoldColor": "0.78039216 0.78039216 0.77254902",
    "CursorColor": "0.78039216 0.78039216 0.77254902",
    "SelectionColor": "0.32549020 0.32549020 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Idle Toes"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Idle Toes.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
