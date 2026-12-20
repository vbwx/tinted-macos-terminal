#!/usr/bin/python3
# Jet Brains Darcula for macOS Terminal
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
    "ANSIRedColor": "0.98039216 0.32549020 0.33333333",
    "ANSIGreenColor": "0.07058824 0.43137255 0.00000000",
    "ANSIYellowColor": "0.42745098 0.61568627 0.94509804",
    "ANSIBlueColor": "0.27058824 0.50588235 0.92156863",
    "ANSIMagentaColor": "0.98039216 0.32941176 1.00000000",
    "ANSICyanColor": "0.20000000 0.76078431 0.75686275",
    "ANSIWhiteColor": "0.67843137 0.67843137 0.67843137",
    "ANSIBrightBlackColor": "0.41960784 0.41960784 0.41960784",
    "ANSIBrightRedColor": "0.98431373 0.44313725 0.44705882",
    "ANSIBrightGreenColor": "0.40392157 1.00000000 0.30980392",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.00000000",
    "ANSIBrightBlueColor": "0.42745098 0.61568627 0.94509804",
    "ANSIBrightMagentaColor": "0.98431373 0.50980392 1.00000000",
    "ANSIBrightCyanColor": "0.37647059 0.82745098 0.81960784",
    "ANSIBrightWhiteColor": "0.93333333 0.93333333 0.93333333",
    "BackgroundColor": "0.12549020 0.12549020 0.12549020",
    "TextColor": "0.59215686 0.59215686 0.59215686",
    "TextBoldColor": "0.59215686 0.59215686 0.59215686",
    "CursorColor": "0.59215686 0.59215686 0.59215686",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Jet Brains Darcula"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Jet Brains Darcula.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
