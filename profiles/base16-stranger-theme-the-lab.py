#!/usr/bin/python3
# Stranger Theme The Lab for macOS Terminal
# License: MIT
# Scheme author: Stranger Theme (https://github.com/stranger-theme/stranger-theme)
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
    "ANSIBlackColor": "0.18039216 0.19215686 0.22745098",
    "ANSIRedColor": "1.00000000 0.25490196 0.21176471",
    "ANSIGreenColor": "0.18039216 0.80000000 0.25098039",
    "ANSIYellowColor": "1.00000000 0.86274510 0.00000000",
    "ANSIBlueColor": "0.49803922 0.85882353 1.00000000",
    "ANSIMagentaColor": "0.69411765 0.05098039 0.78823529",
    "ANSICyanColor": "0.22352941 0.80000000 0.80000000",
    "ANSIWhiteColor": "0.92549020 0.94509804 0.97254902",
    "ANSIBrightBlackColor": "0.45098039 0.52941176 0.61176471",
    "ANSIBrightRedColor": "1.00000000 0.25490196 0.21176471",
    "ANSIBrightGreenColor": "0.18039216 0.80000000 0.25098039",
    "ANSIBrightYellowColor": "1.00000000 0.86274510 0.00000000",
    "ANSIBrightBlueColor": "0.49803922 0.85882353 1.00000000",
    "ANSIBrightMagentaColor": "0.69411765 0.05098039 0.78823529",
    "ANSIBrightCyanColor": "0.22352941 0.80000000 0.80000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.10196078 0.11372549 0.14901961",
    "TextColor": "0.87843137 0.89803922 0.92549020",
    "TextBoldColor": "0.87843137 0.89803922 0.92549020",
    "CursorColor": "0.87843137 0.89803922 0.92549020",
    "SelectionColor": "0.23529412 0.24705882 0.28235294"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Stranger Theme The Lab"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Stranger Theme The Lab.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
