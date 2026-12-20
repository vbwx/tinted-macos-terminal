#!/usr/bin/python3
# Japanesque for macOS Terminal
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
    "ANSIBlackColor": "0.20392157 0.21960784 0.20784314",
    "ANSIRedColor": "0.80784314 0.24313725 0.37647059",
    "ANSIGreenColor": "0.48235294 0.71764706 0.35686275",
    "ANSIYellowColor": "0.07450980 0.34509804 0.47450980",
    "ANSIBlueColor": "0.29803922 0.60000000 0.82745098",
    "ANSIMagentaColor": "0.64705882 0.49803922 0.76862745",
    "ANSICyanColor": "0.21960784 0.60392157 0.67450980",
    "ANSIWhiteColor": "0.97647059 0.98039216 0.96470588",
    "ANSIBrightBlackColor": "0.50196078 0.50980392 0.49803922",
    "ANSIBrightRedColor": "0.81960784 0.55686275 0.65098039",
    "ANSIBrightGreenColor": "0.46274510 0.49411765 0.16862745",
    "ANSIBrightYellowColor": "0.46666667 0.34901961 0.18039216",
    "ANSIBrightBlueColor": "0.07450980 0.34509804 0.47450980",
    "ANSIBrightMagentaColor": "0.37254902 0.25490196 0.56470588",
    "ANSIBrightCyanColor": "0.46274510 0.73333333 0.79215686",
    "ANSIBrightWhiteColor": "0.69411765 0.70980392 0.68235294",
    "BackgroundColor": "0.11372549 0.11372549 0.11372549",
    "TextColor": "0.81568627 0.82352941 0.80784314",
    "TextBoldColor": "0.81568627 0.82352941 0.80784314",
    "CursorColor": "0.81568627 0.82352941 0.80784314",
    "SelectionColor": "0.34509804 0.35294118 0.34509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Japanesque"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Japanesque.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
