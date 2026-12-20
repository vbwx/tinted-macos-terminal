#!/usr/bin/python3
# standardized-dark for macOS Terminal
# License: MIT
# Scheme author: ali (https://github.com/ali-githb/base16-standardized-scheme)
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
    "ANSIBlackColor": "0.18823529 0.18823529 0.18823529",
    "ANSIRedColor": "0.88235294 0.36470588 0.40392157",
    "ANSIGreenColor": "0.36470588 0.69411765 0.16078431",
    "ANSIYellowColor": "0.88235294 0.70196078 0.10196078",
    "ANSIBlueColor": "0.00000000 0.63921569 0.94901961",
    "ANSIMagentaColor": "0.70588235 0.43137255 0.87843137",
    "ANSICyanColor": "0.12941176 0.78823529 0.57254902",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.53725490 0.53725490 0.53725490",
    "ANSIBrightRedColor": "0.88235294 0.36470588 0.40392157",
    "ANSIBrightGreenColor": "0.36470588 0.69411765 0.16078431",
    "ANSIBrightYellowColor": "0.88235294 0.70196078 0.10196078",
    "ANSIBrightBlueColor": "0.00000000 0.63921569 0.94901961",
    "ANSIBrightMagentaColor": "0.70588235 0.43137255 0.87843137",
    "ANSIBrightCyanColor": "0.12941176 0.78823529 0.57254902",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.13333333 0.13333333 0.13333333",
    "TextColor": "0.75294118 0.75294118 0.75294118",
    "TextBoldColor": "0.75294118 0.75294118 0.75294118",
    "CursorColor": "0.75294118 0.75294118 0.75294118",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "standardized-dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "standardized-dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
