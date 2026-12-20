#!/usr/bin/python3
# Royal for macOS Terminal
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
    "ANSIBlackColor": "0.14117647 0.12156863 0.16470588",
    "ANSIRedColor": "0.56470588 0.15294118 0.29411765",
    "ANSIGreenColor": "0.13725490 0.50196078 0.10980392",
    "ANSIYellowColor": "0.56078431 0.72549020 0.97647059",
    "ANSIBlueColor": "0.39215686 0.50196078 0.68627451",
    "ANSIMagentaColor": "0.40000000 0.30196078 0.58823529",
    "ANSICyanColor": "0.54117647 0.66666667 0.74117647",
    "ANSIWhiteColor": "0.31764706 0.28627451 0.39607843",
    "ANSIBrightBlackColor": "0.22352941 0.20392157 0.27450980",
    "ANSIBrightRedColor": "0.83137255 0.20392157 0.42352941",
    "ANSIBrightGreenColor": "0.17254902 0.84705882 0.27058824",
    "ANSIBrightYellowColor": "0.99215686 0.90980392 0.22745098",
    "ANSIBrightBlueColor": "0.56078431 0.72549020 0.97647059",
    "ANSIBrightMagentaColor": "0.64313725 0.47450980 0.88627451",
    "ANSIBrightCyanColor": "0.67058824 0.82745098 0.92156863",
    "ANSIBrightWhiteColor": "0.61568627 0.54509804 0.74117647",
    "BackgroundColor": "0.06274510 0.03137255 0.07843137",
    "TextColor": "0.28627451 0.25882353 0.35294118",
    "TextBoldColor": "0.28627451 0.25882353 0.35294118",
    "CursorColor": "0.28627451 0.25882353 0.35294118",
    "SelectionColor": "0.19215686 0.17647059 0.23529412"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Royal"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Royal.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
