#!/usr/bin/python3
# Stranger Theme Tigers for macOS Terminal
# License: MIT
# Scheme author: Stranger Theme (https://github.com/stranger-theme/stranger-theme)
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
    "ANSIBlackColor": "0.17254902 0.19607843 0.17254902",
    "ANSIRedColor": "0.80000000 0.40000000 0.40000000",
    "ANSIGreenColor": "0.70980392 0.74117647 0.40784314",
    "ANSIYellowColor": "0.94117647 0.77647059 0.45490196",
    "ANSIBlueColor": "0.50588235 0.63529412 0.74509804",
    "ANSIMagentaColor": "0.69803922 0.58039216 0.73333333",
    "ANSICyanColor": "0.54117647 0.74509804 0.71764706",
    "ANSIWhiteColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.45882353 0.53725490 0.45882353",
    "ANSIBrightRedColor": "0.91764706 0.51764706 0.51764706",
    "ANSIBrightGreenColor": "0.82745098 0.85882353 0.52549020",
    "ANSIBrightYellowColor": "1.00000000 0.89411765 0.57254902",
    "ANSIBrightBlueColor": "0.62352941 0.75294118 0.86274510",
    "ANSIBrightMagentaColor": "0.81568627 0.69803922 0.85098039",
    "ANSIBrightCyanColor": "0.65882353 0.86274510 0.83529412",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.09411765 0.11764706 0.09411765",
    "TextColor": "0.96078431 0.96078431 0.96078431",
    "TextBoldColor": "0.96078431 0.96078431 0.96078431",
    "CursorColor": "0.96078431 0.96078431 0.96078431",
    "SelectionColor": "0.21960784 0.27450980 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Stranger Theme Tigers"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Stranger Theme Tigers.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
