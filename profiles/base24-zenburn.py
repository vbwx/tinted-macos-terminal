#!/usr/bin/python3
# Zenburn for macOS Terminal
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
    "ANSIBlackColor": "0.30196078 0.30196078 0.30196078",
    "ANSIRedColor": "0.43921569 0.31372549 0.31372549",
    "ANSIGreenColor": "0.37647059 0.70588235 0.54117647",
    "ANSIYellowColor": "0.58039216 0.74901961 0.95294118",
    "ANSIBlueColor": "0.31372549 0.37647059 0.43921569",
    "ANSIMagentaColor": "0.86274510 0.54901961 0.76470588",
    "ANSICyanColor": "0.54901961 0.81568627 0.82745098",
    "ANSIWhiteColor": "0.86274510 0.86274510 0.80000000",
    "ANSIBrightBlackColor": "0.54509804 0.63921569 0.57647059",
    "ANSIBrightRedColor": "0.86274510 0.63921569 0.63921569",
    "ANSIBrightGreenColor": "0.76470588 0.74901961 0.62352941",
    "ANSIBrightYellowColor": "0.87843137 0.81176471 0.62352941",
    "ANSIBrightBlueColor": "0.58039216 0.74901961 0.95294118",
    "ANSIBrightMagentaColor": "0.92549020 0.57647059 0.82745098",
    "ANSIBrightCyanColor": "0.57647059 0.87843137 0.89019608",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.24705882 0.24705882 0.24705882",
    "TextColor": "0.75686275 0.78823529 0.72549020",
    "TextBoldColor": "0.75686275 0.78823529 0.72549020",
    "CursorColor": "0.75686275 0.78823529 0.72549020",
    "SelectionColor": "0.43921569 0.56470588 0.50196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Zenburn"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Zenburn.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
