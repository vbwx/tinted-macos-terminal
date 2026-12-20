#!/usr/bin/python3
# Hacktober for macOS Terminal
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
    "ANSIBlackColor": "0.09803922 0.09803922 0.09411765",
    "ANSIRedColor": "0.70196078 0.27058824 0.21960784",
    "ANSIGreenColor": "0.34509804 0.46666667 0.26666667",
    "ANSIYellowColor": "0.32549020 0.53725490 0.77254902",
    "ANSIBlueColor": "0.12549020 0.43137255 0.77254902",
    "ANSIMagentaColor": "0.52549020 0.27450980 0.31764706",
    "ANSICyanColor": "0.67450980 0.56862745 0.40000000",
    "ANSIWhiteColor": "0.94509804 0.93333333 0.90588235",
    "ANSIBrightBlackColor": "0.36470588 0.35686275 0.34901961",
    "ANSIBrightRedColor": "0.70196078 0.20000000 0.13725490",
    "ANSIBrightGreenColor": "0.25882353 0.50980392 0.29019608",
    "ANSIBrightYellowColor": "0.78039216 0.35294118 0.13333333",
    "ANSIBrightBlueColor": "0.32549020 0.53725490 0.77254902",
    "ANSIBrightMagentaColor": "0.90588235 0.58431373 0.64705882",
    "ANSIBrightCyanColor": "0.92156863 0.77254902 0.52941176",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.07843137 0.07843137 0.07843137",
    "TextColor": "0.74901961 0.74117647 0.71764706",
    "TextBoldColor": "0.74901961 0.74117647 0.71764706",
    "CursorColor": "0.74901961 0.74117647 0.71764706",
    "SelectionColor": "0.17254902 0.16862745 0.16470588"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Hacktober"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Hacktober.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
