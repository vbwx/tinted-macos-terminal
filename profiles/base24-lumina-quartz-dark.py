#!/usr/bin/python3
# Lumina Quartz Dark for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.10196078 0.10980392 0.11764706",
    "ANSIRedColor": "0.77254902 0.48627451 0.45490196",
    "ANSIGreenColor": "0.61568627 0.84313725 0.71764706",
    "ANSIYellowColor": "0.87450980 0.81176471 0.69019608",
    "ANSIBlueColor": "0.71372549 0.80784314 0.92941176",
    "ANSIMagentaColor": "0.79607843 0.70588235 0.93725490",
    "ANSICyanColor": "0.65882353 0.83529412 0.85882353",
    "ANSIWhiteColor": "0.69019608 0.69411765 0.70196078",
    "ANSIBrightBlackColor": "0.18039216 0.18431373 0.19215686",
    "ANSIBrightRedColor": "0.83529412 0.60392157 0.57647059",
    "ANSIBrightGreenColor": "0.76078431 0.92941176 0.83529412",
    "ANSIBrightYellowColor": "1.00000000 0.89803922 0.69411765",
    "ANSIBrightBlueColor": "0.83921569 0.90980392 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.84313725 0.98039216",
    "ANSIBrightCyanColor": "0.75686275 0.93725490 0.96470588",
    "ANSIBrightWhiteColor": "0.80000000 0.81568627 0.82745098",
    "BackgroundColor": "0.08627451 0.09019608 0.09803922",
    "TextColor": "0.80000000 0.81568627 0.82745098",
    "TextBoldColor": "0.80000000 0.81568627 0.82745098",
    "CursorColor": "0.80000000 0.81568627 0.82745098",
    "SelectionColor": "0.14117647 0.14509804 0.15294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Quartz Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Quartz Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
