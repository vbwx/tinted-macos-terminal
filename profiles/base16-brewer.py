#!/usr/bin/python3
# Brewer for macOS Terminal
# License: MIT
# Scheme author: Timothée Poisot (http://github.com/tpoisot)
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
    "ANSIBlackColor": "0.18039216 0.18431373 0.18823529",
    "ANSIRedColor": "0.89019608 0.10196078 0.10980392",
    "ANSIGreenColor": "0.19215686 0.63921569 0.32941176",
    "ANSIYellowColor": "0.86274510 0.62745098 0.37647059",
    "ANSIBlueColor": "0.19215686 0.50980392 0.74117647",
    "ANSIMagentaColor": "0.45882353 0.41960784 0.69411765",
    "ANSICyanColor": "0.50196078 0.69411765 0.82745098",
    "ANSIWhiteColor": "0.85490196 0.85882353 0.86274510",
    "ANSIBrightBlackColor": "0.45098039 0.45490196 0.45882353",
    "ANSIBrightRedColor": "0.89019608 0.10196078 0.10980392",
    "ANSIBrightGreenColor": "0.19215686 0.63921569 0.32941176",
    "ANSIBrightYellowColor": "0.86274510 0.62745098 0.37647059",
    "ANSIBrightBlueColor": "0.19215686 0.50980392 0.74117647",
    "ANSIBrightMagentaColor": "0.45882353 0.41960784 0.69411765",
    "ANSIBrightCyanColor": "0.50196078 0.69411765 0.82745098",
    "ANSIBrightWhiteColor": "0.98823529 0.99215686 0.99607843",
    "BackgroundColor": "0.04705882 0.05098039 0.05490196",
    "TextColor": "0.71764706 0.72156863 0.72549020",
    "TextBoldColor": "0.71764706 0.72156863 0.72549020",
    "CursorColor": "0.71764706 0.72156863 0.72549020",
    "SelectionColor": "0.31764706 0.32156863 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Brewer"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Brewer.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
