#!/usr/bin/python3
# Pro Light for macOS Terminal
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
    "ANSIBlackColor": "0.94509804 0.94509804 0.94509804",
    "ANSIRedColor": "0.89411765 0.28627451 0.16862745",
    "ANSIGreenColor": "0.31372549 0.81568627 0.28235294",
    "ANSIYellowColor": "0.77254902 0.76470588 0.25098039",
    "ANSIBlueColor": "0.22745098 0.45882353 1.00000000",
    "ANSIMagentaColor": "0.92549020 0.39607843 0.90588235",
    "ANSICyanColor": "0.30588235 0.81960784 0.86666667",
    "ANSIWhiteColor": "0.19607843 0.19607843 0.19607843",
    "ANSIBrightBlackColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightRedColor": "1.00000000 0.40000000 0.25098039",
    "ANSIBrightGreenColor": "0.38039216 0.93333333 0.33725490",
    "ANSIBrightYellowColor": "0.94901961 0.94117647 0.33333333",
    "ANSIBrightBlueColor": "0.00000000 0.50588235 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.49019608 0.99607843",
    "ANSIBrightCyanColor": "0.37647059 0.96470588 0.97254902",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "0.99607843 1.00000000 1.00000000",
    "TextColor": "0.30980392 0.30980392 0.30980392",
    "TextBoldColor": "0.30980392 0.30980392 0.30980392",
    "CursorColor": "0.30980392 0.30980392 0.30980392",
    "SelectionColor": "0.86274510 0.86274510 0.86274510"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pro Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pro Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
