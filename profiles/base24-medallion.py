#!/usr/bin/python3
# Medallion for macOS Terminal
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
    "ANSIRedColor": "0.70980392 0.29803922 0.00000000",
    "ANSIGreenColor": "0.48627451 0.54117647 0.08627451",
    "ANSIYellowColor": "0.67058824 0.72156863 1.00000000",
    "ANSIBlueColor": "0.37647059 0.41960784 0.68627451",
    "ANSIMagentaColor": "0.54509804 0.34901961 0.56470588",
    "ANSICyanColor": "0.56470588 0.41960784 0.14509804",
    "ANSIWhiteColor": "0.78823529 0.75686275 0.60000000",
    "ANSIBrightBlackColor": "0.47058824 0.42745098 0.21960784",
    "ANSIBrightRedColor": "1.00000000 0.56862745 0.28235294",
    "ANSIBrightGreenColor": "0.69411765 0.78823529 0.22745098",
    "ANSIBrightYellowColor": "1.00000000 0.89411765 0.28627451",
    "ANSIBrightBlueColor": "0.67058824 0.72156863 1.00000000",
    "ANSIBrightMagentaColor": "0.99607843 0.62352941 1.00000000",
    "ANSIBrightCyanColor": "1.00000000 0.73333333 0.31764706",
    "ANSIBrightWhiteColor": "0.99607843 0.83529412 0.59215686",
    "BackgroundColor": "0.11372549 0.09411765 0.03137255",
    "TextColor": "0.68235294 0.64705882 0.47058824",
    "TextBoldColor": "0.68235294 0.64705882 0.47058824",
    "CursorColor": "0.68235294 0.64705882 0.47058824",
    "SelectionColor": "0.36862745 0.31764706 0.09411765"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Medallion"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Medallion.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
