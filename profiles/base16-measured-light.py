#!/usr/bin/python3
# Measured Light for macOS Terminal
# License: MIT
# Scheme author: Measured (https://measured.co)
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
    "ANSIBlackColor": "0.97647059 0.96078431 0.94509804",
    "ANSIRedColor": "0.67450980 0.12156863 0.20784314",
    "ANSIGreenColor": "0.04705882 0.40784314 0.04705882",
    "ANSIYellowColor": "0.39215686 0.35294118 0.00000000",
    "ANSIBlueColor": "0.00392157 0.34509804 0.67843137",
    "ANSIMagentaColor": "0.40000000 0.27058824 0.76078431",
    "ANSICyanColor": "0.00392157 0.44313725 0.43529412",
    "ANSIWhiteColor": "0.09411765 0.09411765 0.09411765",
    "ANSIBrightBlackColor": "0.35294118 0.35294118 0.35294118",
    "ANSIBrightRedColor": "0.67450980 0.12156863 0.20784314",
    "ANSIBrightGreenColor": "0.04705882 0.40784314 0.04705882",
    "ANSIBrightYellowColor": "0.39215686 0.35294118 0.00000000",
    "ANSIBrightBlueColor": "0.00392157 0.34509804 0.67843137",
    "ANSIBrightMagentaColor": "0.40000000 0.27058824 0.76078431",
    "ANSIBrightCyanColor": "0.00392157 0.44313725 0.43529412",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "0.99215686 0.97647059 0.96078431",
    "TextColor": "0.16078431 0.16078431 0.16078431",
    "TextBoldColor": "0.16078431 0.16078431 0.16078431",
    "CursorColor": "0.16078431 0.16078431 0.16078431",
    "SelectionColor": "1.00000000 0.91764706 0.85490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Measured Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Measured Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
