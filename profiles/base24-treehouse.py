#!/usr/bin/python3
# Treehouse for macOS Terminal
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
    "ANSIBlackColor": "0.19607843 0.07058824 0.00000000",
    "ANSIRedColor": "0.69411765 0.15294118 0.05490196",
    "ANSIGreenColor": "0.26666667 0.66274510 0.00000000",
    "ANSIYellowColor": "0.52156863 0.81176471 0.92549020",
    "ANSIBlueColor": "0.34117647 0.51764706 0.60000000",
    "ANSIMagentaColor": "0.58823529 0.21176471 0.23529412",
    "ANSICyanColor": "0.69803922 0.34901961 0.11372549",
    "ANSIWhiteColor": "0.46666667 0.41960784 0.32549020",
    "ANSIBrightBlackColor": "0.30980392 0.26274510 0.18823529",
    "ANSIBrightRedColor": "0.92941176 0.36078431 0.12549020",
    "ANSIBrightGreenColor": "0.33333333 0.94901961 0.21568627",
    "ANSIBrightYellowColor": "0.94509804 0.71764706 0.19215686",
    "ANSIBrightBlueColor": "0.52156863 0.81176471 0.92549020",
    "ANSIBrightMagentaColor": "0.87843137 0.29411765 0.35294118",
    "ANSIBrightCyanColor": "0.94117647 0.49019608 0.07843137",
    "ANSIBrightWhiteColor": "1.00000000 0.78431373 0.00000000",
    "BackgroundColor": "0.09803922 0.09803922 0.09803922",
    "TextColor": "0.41176471 0.36470588 0.27843137",
    "TextBoldColor": "0.41176471 0.36470588 0.27843137",
    "CursorColor": "0.41176471 0.36470588 0.27843137",
    "SelectionColor": "0.25882353 0.21176471 0.14509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Treehouse"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Treehouse.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
