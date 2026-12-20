#!/usr/bin/python3
# Under The Sea for macOS Terminal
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
    "ANSIBlackColor": "0.00784314 0.12549020 0.14901961",
    "ANSIRedColor": "0.69411765 0.18431373 0.17254902",
    "ANSIGreenColor": "0.00000000 0.66274510 0.25098039",
    "ANSIYellowColor": "0.38039216 0.83137255 0.72549020",
    "ANSIBlueColor": "0.26666667 0.60000000 0.52156863",
    "ANSIMagentaColor": "0.00000000 0.34901961 0.61176471",
    "ANSICyanColor": "0.36078431 0.49411765 0.09803922",
    "ANSIWhiteColor": "0.25098039 0.33333333 0.32941176",
    "ANSIBrightBlackColor": "0.22352941 0.27843137 0.31764706",
    "ANSIBrightRedColor": "1.00000000 0.25882353 0.25882353",
    "ANSIBrightGreenColor": "0.16470588 0.91764706 0.36862745",
    "ANSIBrightYellowColor": "0.55294118 0.82745098 0.99215686",
    "ANSIBrightBlueColor": "0.38039216 0.83137255 0.72549020",
    "ANSIBrightMagentaColor": "0.07058824 0.59607843 1.00000000",
    "ANSIBrightCyanColor": "0.59607843 0.81176471 0.15686275",
    "ANSIBrightWhiteColor": "0.34509804 0.98039216 0.83921569",
    "BackgroundColor": "0.00000000 0.06274510 0.08235294",
    "TextColor": "0.23921569 0.31372549 0.32549020",
    "TextBoldColor": "0.23921569 0.31372549 0.32549020",
    "CursorColor": "0.23921569 0.31372549 0.32549020",
    "SelectionColor": "0.21568627 0.26274510 0.31372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Under The Sea"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Under The Sea.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
