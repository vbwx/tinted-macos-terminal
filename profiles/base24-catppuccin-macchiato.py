#!/usr/bin/python3
# Catppuccin Macchiato for macOS Terminal
# License: MIT
# Scheme author: https://github.com/catppuccin/catppuccin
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
    "ANSIBlackColor": "0.11764706 0.12549020 0.18823529",
    "ANSIRedColor": "0.92941176 0.52941176 0.58823529",
    "ANSIGreenColor": "0.65098039 0.85490196 0.58431373",
    "ANSIYellowColor": "0.93333333 0.83137255 0.62352941",
    "ANSIBlueColor": "0.54117647 0.67843137 0.95686275",
    "ANSIMagentaColor": "0.77647059 0.62745098 0.96470588",
    "ANSICyanColor": "0.54509804 0.83529412 0.79215686",
    "ANSIWhiteColor": "0.95686275 0.85882353 0.83921569",
    "ANSIBrightBlackColor": "0.28627451 0.30196078 0.39215686",
    "ANSIBrightRedColor": "0.93333333 0.60000000 0.62745098",
    "ANSIBrightGreenColor": "0.65098039 0.85490196 0.58431373",
    "ANSIBrightYellowColor": "0.95686275 0.85882353 0.83921569",
    "ANSIBrightBlueColor": "0.49019608 0.76862745 0.89411765",
    "ANSIBrightMagentaColor": "0.96078431 0.74117647 0.90196078",
    "ANSIBrightCyanColor": "0.56862745 0.84313725 0.89019608",
    "ANSIBrightWhiteColor": "0.71764706 0.74117647 0.97254902",
    "BackgroundColor": "0.14117647 0.15294118 0.22745098",
    "TextColor": "0.79215686 0.82745098 0.96078431",
    "TextBoldColor": "0.79215686 0.82745098 0.96078431",
    "CursorColor": "0.79215686 0.82745098 0.96078431",
    "SelectionColor": "0.21176471 0.22745098 0.30980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Catppuccin Macchiato"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Catppuccin Macchiato.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
