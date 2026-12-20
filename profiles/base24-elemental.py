#!/usr/bin/python3
# Elemental for macOS Terminal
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
    "ANSIBlackColor": "0.23529412 0.23137255 0.18823529",
    "ANSIRedColor": "0.59215686 0.15686275 0.05882353",
    "ANSIGreenColor": "0.27843137 0.60000000 0.25882353",
    "ANSIYellowColor": "0.47058824 0.84705882 0.84705882",
    "ANSIBlueColor": "0.28627451 0.49803922 0.49019608",
    "ANSIMagentaColor": "0.49411765 0.30588235 0.18039216",
    "ANSICyanColor": "0.21960784 0.49803922 0.34509804",
    "ANSIWhiteColor": "0.50196078 0.47450980 0.45490196",
    "ANSIBrightBlackColor": "0.37254902 0.36470588 0.31372549",
    "ANSIBrightRedColor": "0.87450980 0.31372549 0.16470588",
    "ANSIBrightGreenColor": "0.37647059 0.87843137 0.43529412",
    "ANSIBrightYellowColor": "0.83921569 0.59607843 0.15294118",
    "ANSIBrightBlueColor": "0.47058824 0.84705882 0.84705882",
    "ANSIBrightMagentaColor": "0.80392157 0.48627451 0.32549020",
    "ANSIBrightCyanColor": "0.34509804 0.83529412 0.59607843",
    "ANSIBrightWhiteColor": "1.00000000 0.94509804 0.90980392",
    "BackgroundColor": "0.12941176 0.12941176 0.10980392",
    "TextColor": "0.45882353 0.43529412 0.40784314",
    "TextBoldColor": "0.45882353 0.43529412 0.40784314",
    "CursorColor": "0.45882353 0.43529412 0.40784314",
    "SelectionColor": "0.32941176 0.32941176 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Elemental"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Elemental.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
