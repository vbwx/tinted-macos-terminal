#!/usr/bin/python3
# Cupcake for macOS Terminal
# License: MIT
# Scheme author: Chris Kempson (http://chriskempson.com)
# Scheme system: base16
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base16")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.94901961 0.94509804 0.95686275",
    "ANSIRedColor": "0.83529412 0.49411765 0.52156863",
    "ANSIGreenColor": "0.63921569 0.70196078 0.40392157",
    "ANSIYellowColor": "0.86274510 0.69411765 0.42352941",
    "ANSIBlueColor": "0.44705882 0.59215686 0.72549020",
    "ANSIMagentaColor": "0.73333333 0.60000000 0.70588235",
    "ANSICyanColor": "0.41176471 0.66274510 0.65490196",
    "ANSIWhiteColor": "0.44705882 0.40392157 0.49411765",
    "ANSIBrightBlackColor": "0.74901961 0.72549020 0.77647059",
    "ANSIBrightRedColor": "0.83529412 0.49411765 0.52156863",
    "ANSIBrightGreenColor": "0.63921569 0.70196078 0.40392157",
    "ANSIBrightYellowColor": "0.86274510 0.69411765 0.42352941",
    "ANSIBrightBlueColor": "0.44705882 0.59215686 0.72549020",
    "ANSIBrightMagentaColor": "0.73333333 0.60000000 0.70588235",
    "ANSIBrightCyanColor": "0.41176471 0.66274510 0.65490196",
    "ANSIBrightWhiteColor": "0.34509804 0.31372549 0.38431373",
    "BackgroundColor": "0.98431373 0.94509804 0.94901961",
    "TextColor": "0.54509804 0.50588235 0.59607843",
    "TextBoldColor": "0.54509804 0.50588235 0.59607843",
    "CursorColor": "0.54509804 0.50588235 0.59607843",
    "SelectionColor": "0.84705882 0.83529412 0.86666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cupcake"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cupcake.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
