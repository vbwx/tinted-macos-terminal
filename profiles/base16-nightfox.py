#!/usr/bin/python3
# nightfox for macOS Terminal
# License: MIT
# Scheme author: EdenEast (https://github.com/EdenEast)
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
    "ANSIBlackColor": "0.12941176 0.18039216 0.24705882",
    "ANSIRedColor": "0.78823529 0.30980392 0.42745098",
    "ANSIGreenColor": "0.50588235 0.69803922 0.60392157",
    "ANSIYellowColor": "0.85882353 0.75294118 0.45490196",
    "ANSIBlueColor": "0.44313725 0.61176471 0.83921569",
    "ANSIMagentaColor": "0.61568627 0.47450980 0.83921569",
    "ANSICyanColor": "0.38823529 0.80392157 0.81176471",
    "ANSIWhiteColor": "0.68235294 0.68627451 0.69019608",
    "ANSIBrightBlackColor": "0.34117647 0.34509804 0.37647059",
    "ANSIBrightRedColor": "0.78823529 0.30980392 0.42745098",
    "ANSIBrightGreenColor": "0.50588235 0.69803922 0.60392157",
    "ANSIBrightYellowColor": "0.85882353 0.75294118 0.45490196",
    "ANSIBrightBlueColor": "0.44313725 0.61176471 0.83921569",
    "ANSIBrightMagentaColor": "0.61568627 0.47450980 0.83921569",
    "ANSIBrightCyanColor": "0.38823529 0.80392157 0.81176471",
    "ANSIBrightWhiteColor": "0.89411765 0.89411765 0.89803922",
    "BackgroundColor": "0.09803922 0.13725490 0.18823529",
    "TextColor": "0.80392157 0.80784314 0.81176471",
    "TextBoldColor": "0.80392157 0.80784314 0.81176471",
    "CursorColor": "0.80392157 0.80784314 0.81176471",
    "SelectionColor": "0.16078431 0.22352941 0.30980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "nightfox"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "nightfox.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
