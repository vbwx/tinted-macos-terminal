#!/usr/bin/python3
# Banana Blueberry for macOS Terminal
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
    "ANSIBlackColor": "0.08627451 0.07843137 0.11764706",
    "ANSIRedColor": "1.00000000 0.41568627 0.49411765",
    "ANSIGreenColor": "0.00000000 0.73725490 0.60784314",
    "ANSIYellowColor": "0.56862745 1.00000000 0.95294118",
    "ANSIBlueColor": "0.13333333 0.90980392 0.87450980",
    "ANSIMagentaColor": "0.86274510 0.22352941 0.41176471",
    "ANSICyanColor": "0.33333333 0.71372549 0.75686275",
    "ANSIWhiteColor": "0.94509804 0.94509804 0.94509804",
    "ANSIBrightBlackColor": "0.44705882 0.47450980 0.52156863",
    "ANSIBrightRedColor": "0.99215686 0.61960784 0.63137255",
    "ANSIBrightGreenColor": "0.59215686 0.76470588 0.47058824",
    "ANSIBrightYellowColor": "0.97647059 0.89411765 0.41568627",
    "ANSIBrightBlueColor": "0.56862745 1.00000000 0.95294118",
    "ANSIBrightMagentaColor": "0.85490196 0.43921569 0.83529412",
    "ANSIBrightCyanColor": "0.73725490 0.94901961 0.99607843",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.09803922 0.07450980 0.13333333",
    "TextColor": "0.77647059 0.78823529 0.80392157",
    "TextBoldColor": "0.77647059 0.78823529 0.80392157",
    "CursorColor": "0.77647059 0.78823529 0.80392157",
    "SelectionColor": "0.28235294 0.31764706 0.38039216"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Banana Blueberry"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Banana Blueberry.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
