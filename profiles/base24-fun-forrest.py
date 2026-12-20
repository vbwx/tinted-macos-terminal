#!/usr/bin/python3
# Fun Forrest for macOS Terminal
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
    "ANSIRedColor": "0.83529412 0.14509804 0.16862745",
    "ANSIGreenColor": "0.56470588 0.60784314 0.00000000",
    "ANSIYellowColor": "0.48627451 0.78823529 0.80784314",
    "ANSIBlueColor": "0.27450980 0.59607843 0.63529412",
    "ANSIMagentaColor": "0.54901961 0.25882353 0.19215686",
    "ANSICyanColor": "0.85098039 0.50588235 0.07058824",
    "ANSIWhiteColor": "0.86666667 0.75686275 0.39607843",
    "ANSIBrightBlackColor": "0.58431373 0.49803922 0.34509804",
    "ANSIBrightRedColor": "0.89411765 0.34901961 0.10588235",
    "ANSIBrightGreenColor": "0.74901961 0.77647059 0.34901961",
    "ANSIBrightYellowColor": "1.00000000 0.79215686 0.10588235",
    "ANSIBrightBlueColor": "0.48627451 0.78823529 0.80784314",
    "ANSIBrightMagentaColor": "0.81960784 0.38823529 0.28627451",
    "ANSIBrightCyanColor": "0.90196078 0.66274510 0.41960784",
    "ANSIBrightWhiteColor": "1.00000000 0.91372549 0.63921569",
    "BackgroundColor": "0.14117647 0.07058824 0.00000000",
    "TextColor": "0.77254902 0.67058824 0.37647059",
    "TextBoldColor": "0.77254902 0.67058824 0.37647059",
    "CursorColor": "0.77254902 0.67058824 0.37647059",
    "SelectionColor": "0.49411765 0.41176471 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Fun Forrest"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Fun Forrest.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
