#!/usr/bin/python3
# Highway for macOS Terminal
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
    "ANSIRedColor": "0.81176471 0.05098039 0.09019608",
    "ANSIGreenColor": "0.07058824 0.50196078 0.20000000",
    "ANSIYellowColor": "0.30980392 0.76078431 0.99215686",
    "ANSIBlueColor": "0.00000000 0.41568627 0.70196078",
    "ANSIMagentaColor": "0.41568627 0.14901961 0.45490196",
    "ANSICyanColor": "0.21960784 0.27058824 0.38823529",
    "ANSIWhiteColor": "0.92941176 0.92941176 0.92941176",
    "ANSIBrightBlackColor": "0.50196078 0.46274510 0.44705882",
    "ANSIBrightRedColor": "0.93725490 0.49019608 0.09019608",
    "ANSIBrightGreenColor": "0.69411765 0.81960784 0.18823529",
    "ANSIBrightYellowColor": "1.00000000 0.94509804 0.12156863",
    "ANSIBrightBlueColor": "0.30980392 0.76078431 0.99215686",
    "ANSIBrightMagentaColor": "0.87058824 0.00000000 0.43921569",
    "ANSIBrightCyanColor": "0.36078431 0.30980392 0.28627451",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 0.99607843",
    "BackgroundColor": "0.12941176 0.13333333 0.14117647",
    "TextColor": "0.78431373 0.77254902 0.76862745",
    "TextBoldColor": "0.78431373 0.77254902 0.76862745",
    "CursorColor": "0.78431373 0.77254902 0.76862745",
    "SelectionColor": "0.36078431 0.30980392 0.28627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Highway"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Highway.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
