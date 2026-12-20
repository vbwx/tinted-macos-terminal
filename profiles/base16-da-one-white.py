#!/usr/bin/python3
# Da One White for macOS Terminal
# License: MIT
# Scheme author: NNB (https://github.com/NNBnh)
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
    "ANSIBlackColor": "0.78431373 0.78431373 0.78431373",
    "ANSIRedColor": "0.87058824 0.36470588 0.43137255",
    "ANSIGreenColor": "0.46274510 0.65882353 0.36470588",
    "ANSIYellowColor": "0.70196078 0.40784314 0.30980392",
    "ANSIBlueColor": "0.34509804 0.56470588 0.97254902",
    "ANSIMagentaColor": "0.75686275 0.45098039 0.81960784",
    "ANSICyanColor": "0.39215686 0.70980392 0.65490196",
    "ANSIWhiteColor": "0.00000000 0.00000000 0.00000000",
    "ANSIBrightBlackColor": "0.34509804 0.34509804 0.34509804",
    "ANSIBrightRedColor": "0.87058824 0.36470588 0.43137255",
    "ANSIBrightGreenColor": "0.46274510 0.65882353 0.36470588",
    "ANSIBrightYellowColor": "0.70196078 0.40784314 0.30980392",
    "ANSIBrightBlueColor": "0.34509804 0.56470588 0.97254902",
    "ANSIBrightMagentaColor": "0.75686275 0.45098039 0.81960784",
    "ANSIBrightCyanColor": "0.39215686 0.70980392 0.65490196",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.09411765 0.09411765 0.09411765",
    "TextBoldColor": "0.09411765 0.09411765 0.09411765",
    "CursorColor": "0.09411765 0.09411765 0.09411765",
    "SelectionColor": "0.53333333 0.53333333 0.53333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Da One White"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Da One White.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
