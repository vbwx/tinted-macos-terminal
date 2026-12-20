#!/usr/bin/python3
# Woodland for macOS Terminal
# License: MIT
# Scheme author: Jay Cornwall (https://jcornwall.com)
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
    "ANSIBlackColor": "0.18823529 0.16862745 0.14509804",
    "ANSIRedColor": "0.82745098 0.36078431 0.36078431",
    "ANSIGreenColor": "0.71764706 0.72941176 0.32549020",
    "ANSIYellowColor": "0.87843137 0.67450980 0.08627451",
    "ANSIBlueColor": "0.53333333 0.64313725 0.82745098",
    "ANSIMagentaColor": "0.73333333 0.56470588 0.88627451",
    "ANSICyanColor": "0.43137255 0.72549020 0.34509804",
    "ANSIWhiteColor": "0.84313725 0.78431373 0.73725490",
    "ANSIBrightBlackColor": "0.61568627 0.54509804 0.43921569",
    "ANSIBrightRedColor": "0.82745098 0.36078431 0.36078431",
    "ANSIBrightGreenColor": "0.71764706 0.72941176 0.32549020",
    "ANSIBrightYellowColor": "0.87843137 0.67450980 0.08627451",
    "ANSIBrightBlueColor": "0.53333333 0.64313725 0.82745098",
    "ANSIBrightMagentaColor": "0.73333333 0.56470588 0.88627451",
    "ANSIBrightCyanColor": "0.43137255 0.72549020 0.34509804",
    "ANSIBrightWhiteColor": "0.89411765 0.83137255 0.78431373",
    "BackgroundColor": "0.13725490 0.11764706 0.09411765",
    "TextColor": "0.79215686 0.73725490 0.69411765",
    "TextBoldColor": "0.79215686 0.73725490 0.69411765",
    "CursorColor": "0.79215686 0.73725490 0.69411765",
    "SelectionColor": "0.28235294 0.25490196 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Woodland"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Woodland.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
