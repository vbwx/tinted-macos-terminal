#!/usr/bin/python3
# Precious Dark Eleven for macOS Terminal
# License: MIT
# Scheme author: 4lex4 &lt;4lex49@zoho.com&gt;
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
    "ANSIBlackColor": "0.16078431 0.16862745 0.17647059",
    "ANSIRedColor": "1.00000000 0.52941176 0.50980392",
    "ANSIGreenColor": "0.58431373 0.71372549 0.34509804",
    "ANSIYellowColor": "0.81568627 0.64705882 0.26274510",
    "ANSIBlueColor": "0.40784314 0.69019608 0.93333333",
    "ANSIMagentaColor": "0.71764706 0.60000000 0.99607843",
    "ANSICyanColor": "0.25882353 0.74117647 0.65490196",
    "ANSIWhiteColor": "0.72156863 0.71764706 0.71372549",
    "ANSIBrightBlackColor": "0.52156863 0.52156863 0.52156863",
    "ANSIBrightRedColor": "1.00000000 0.52941176 0.50980392",
    "ANSIBrightGreenColor": "0.58431373 0.71372549 0.34509804",
    "ANSIBrightYellowColor": "0.81568627 0.64705882 0.26274510",
    "ANSIBrightBlueColor": "0.40784314 0.69019608 0.93333333",
    "ANSIBrightMagentaColor": "0.71764706 0.60000000 0.99607843",
    "ANSIBrightCyanColor": "0.25882353 0.74117647 0.65490196",
    "ANSIBrightWhiteColor": "0.72156863 0.71764706 0.71372549",
    "BackgroundColor": "0.10980392 0.11764706 0.12549020",
    "TextColor": "0.72156863 0.71764706 0.71372549",
    "TextBoldColor": "0.72156863 0.71764706 0.71372549",
    "CursorColor": "0.72156863 0.71764706 0.71372549",
    "SelectionColor": "0.21568627 0.22352941 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Precious Dark Eleven"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Precious Dark Eleven.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
