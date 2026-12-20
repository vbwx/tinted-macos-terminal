#!/usr/bin/python3
# vice for macOS Terminal
# License: MIT
# Scheme author: Thomas Leon Highbaugh thighbaugh@zoho.com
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
    "ANSIBlackColor": "0.13333333 0.14901961 0.17647059",
    "ANSIRedColor": "1.00000000 0.16078431 0.65882353",
    "ANSIGreenColor": "0.04313725 0.67843137 1.00000000",
    "ANSIYellowColor": "0.94117647 1.00000000 0.66666667",
    "ANSIBlueColor": "0.00000000 0.91764706 1.00000000",
    "ANSIMagentaColor": "0.00000000 0.96470588 0.85098039",
    "ANSICyanColor": "0.50980392 0.39607843 1.00000000",
    "ANSIWhiteColor": "0.69803922 0.74901961 0.85098039",
    "ANSIBrightBlackColor": "0.21960784 0.22745098 0.27843137",
    "ANSIBrightRedColor": "1.00000000 0.16078431 0.65882353",
    "ANSIBrightGreenColor": "0.04313725 0.67843137 1.00000000",
    "ANSIBrightYellowColor": "0.94117647 1.00000000 0.66666667",
    "ANSIBrightBlueColor": "0.00000000 0.91764706 1.00000000",
    "ANSIBrightMagentaColor": "0.00000000 0.96470588 0.85098039",
    "ANSIBrightCyanColor": "0.50980392 0.39607843 1.00000000",
    "ANSIBrightWhiteColor": "0.95686275 0.95686275 0.96862745",
    "BackgroundColor": "0.09019608 0.09803922 0.11764706",
    "TextColor": "0.54509804 0.61176471 0.74509804",
    "TextBoldColor": "0.54509804 0.61176471 0.74509804",
    "CursorColor": "0.54509804 0.61176471 0.74509804",
    "SelectionColor": "0.23529412 0.24705882 0.29803922"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "vice"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "vice.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
