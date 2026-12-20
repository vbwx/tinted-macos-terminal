#!/usr/bin/python3
# Brogrammer for macOS Terminal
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
    "ANSIBlackColor": "0.12156863 0.12156863 0.12156863",
    "ANSIRedColor": "0.96862745 0.06666667 0.09411765",
    "ANSIGreenColor": "0.17254902 0.77254902 0.36470588",
    "ANSIYellowColor": "0.05882353 0.50196078 0.83529412",
    "ANSIBlueColor": "0.16470588 0.51764706 0.82352941",
    "ANSIMagentaColor": "0.30588235 0.34901961 0.71764706",
    "ANSICyanColor": "0.05882353 0.50196078 0.83529412",
    "ANSIWhiteColor": "0.89019608 0.90196078 0.92941176",
    "ANSIBrightBlackColor": "0.20392157 0.23921569 0.31372549",
    "ANSIBrightRedColor": "0.87058824 0.20392157 0.18039216",
    "ANSIBrightGreenColor": "0.11372549 0.82352941 0.37647059",
    "ANSIBrightYellowColor": "0.94901961 0.74117647 0.03529412",
    "ANSIBrightBlueColor": "0.31372549 0.60784314 0.86274510",
    "ANSIBrightMagentaColor": "0.32156863 0.30980392 0.72549020",
    "ANSIBrightCyanColor": "0.15686275 0.60392157 0.94117647",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.07450980 0.07450980 0.07450980",
    "TextColor": "0.75686275 0.78431373 0.84313725",
    "TextBoldColor": "0.75686275 0.78431373 0.84313725",
    "CursorColor": "0.75686275 0.78431373 0.84313725",
    "SelectionColor": "0.16470588 0.19215686 0.25490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Brogrammer"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Brogrammer.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
