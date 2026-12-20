#!/usr/bin/python3
# Challenger Deep for macOS Terminal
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
    "ANSIBlackColor": "0.07843137 0.06666667 0.15294118",
    "ANSIRedColor": "1.00000000 0.32941176 0.34509804",
    "ANSIGreenColor": "0.38431373 0.81960784 0.58823529",
    "ANSIYellowColor": "0.56862745 0.86666667 1.00000000",
    "ANSIBlueColor": "0.39607843 0.69803922 1.00000000",
    "ANSIMagentaColor": "0.56470588 0.42352941 1.00000000",
    "ANSICyanColor": "0.38823529 0.94901961 0.94509804",
    "ANSIWhiteColor": "0.65098039 0.70196078 0.80000000",
    "ANSIBrightBlackColor": "0.41568627 0.42352941 0.54117647",
    "ANSIBrightRedColor": "1.00000000 0.50196078 0.50196078",
    "ANSIBrightGreenColor": "0.58431373 1.00000000 0.64313725",
    "ANSIBrightYellowColor": "1.00000000 0.91372549 0.66666667",
    "ANSIBrightBlueColor": "0.56862745 0.86666667 1.00000000",
    "ANSIBrightMagentaColor": "0.78823529 0.56862745 0.88235294",
    "ANSIBrightCyanColor": "0.66666667 1.00000000 0.89411765",
    "ANSIBrightWhiteColor": "0.79607843 0.89019608 0.90588235",
    "BackgroundColor": "0.11764706 0.10980392 0.19215686",
    "TextColor": "0.57254902 0.60784314 0.71372549",
    "TextBoldColor": "0.57254902 0.60784314 0.71372549",
    "CursorColor": "0.57254902 0.60784314 0.71372549",
    "SelectionColor": "0.33725490 0.33333333 0.45882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Challenger Deep"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Challenger Deep.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
