#!/usr/bin/python3
# Space Gray Eighties for macOS Terminal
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
    "ANSIBlackColor": "0.08235294 0.09019608 0.10980392",
    "ANSIRedColor": "0.92549020 0.37254902 0.40392157",
    "ANSIGreenColor": "0.50196078 0.65490196 0.38823529",
    "ANSIYellowColor": "0.30196078 0.51372549 0.81568627",
    "ANSIBlueColor": "0.32941176 0.52156863 0.75294118",
    "ANSIMagentaColor": "0.74901961 0.51372549 0.75294118",
    "ANSICyanColor": "0.34117647 0.76078431 0.75294118",
    "ANSIWhiteColor": "0.93333333 0.92549020 0.90588235",
    "ANSIBrightBlackColor": "0.48235294 0.47843137 0.47450980",
    "ANSIBrightRedColor": "1.00000000 0.41176471 0.45098039",
    "ANSIBrightGreenColor": "0.57647059 0.82745098 0.57647059",
    "ANSIBrightYellowColor": "1.00000000 0.81960784 0.33725490",
    "ANSIBrightBlueColor": "0.30196078 0.51372549 0.81568627",
    "ANSIBrightMagentaColor": "1.00000000 0.33333333 1.00000000",
    "ANSIBrightCyanColor": "0.51372549 0.90980392 0.89411765",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.12941176 0.12941176 0.12941176",
    "TextColor": "0.78039216 0.77647059 0.76078431",
    "TextBoldColor": "0.78039216 0.77647059 0.76078431",
    "CursorColor": "0.78039216 0.77647059 0.76078431",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Space Gray Eighties"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Space Gray Eighties.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
