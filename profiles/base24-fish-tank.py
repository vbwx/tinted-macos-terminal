#!/usr/bin/python3
# Fish Tank for macOS Terminal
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
    "ANSIBlackColor": "0.01176471 0.02352941 0.23529412",
    "ANSIRedColor": "0.77647059 0.00000000 0.28627451",
    "ANSIGreenColor": "0.67058824 0.94509804 0.34117647",
    "ANSIYellowColor": "0.69411765 0.74117647 0.97647059",
    "ANSIBlueColor": "0.32156863 0.37254902 0.72156863",
    "ANSIMagentaColor": "0.59215686 0.43529412 0.50588235",
    "ANSICyanColor": "0.58823529 0.52549020 0.38431373",
    "ANSIWhiteColor": "0.92549020 0.93725490 0.98823529",
    "ANSIBrightBlackColor": "0.54901961 0.49803922 0.38823529",
    "ANSIBrightRedColor": "0.85098039 0.29019608 0.54117647",
    "ANSIBrightGreenColor": "0.85490196 1.00000000 0.65882353",
    "ANSIBrightYellowColor": "0.99607843 0.90196078 0.65882353",
    "ANSIBrightBlueColor": "0.69411765 0.74117647 0.97647059",
    "ANSIBrightMagentaColor": "0.99215686 0.64313725 0.80000000",
    "ANSIBrightCyanColor": "0.64313725 0.73725490 0.52549020",
    "ANSIBrightWhiteColor": "0.96470588 1.00000000 0.92549020",
    "BackgroundColor": "0.13333333 0.14117647 0.21176471",
    "TextColor": "0.80000000 0.78823529 0.78823529",
    "TextBoldColor": "0.80000000 0.78823529 0.78823529",
    "CursorColor": "0.80000000 0.78823529 0.78823529",
    "SelectionColor": "0.42352941 0.35294118 0.18823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Fish Tank"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Fish Tank.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
