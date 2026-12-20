#!/usr/bin/python3
# Spacemacs for macOS Terminal
# License: MIT
# Scheme author: Nasser Alshammari (https://github.com/nashamri/spacemacs-theme)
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
    "ANSIBlackColor": "0.15686275 0.15686275 0.15686275",
    "ANSIRedColor": "0.94901961 0.14117647 0.12156863",
    "ANSIGreenColor": "0.40392157 0.69411765 0.11372549",
    "ANSIYellowColor": "0.69411765 0.58431373 0.11372549",
    "ANSIBlueColor": "0.30980392 0.59215686 0.84313725",
    "ANSIMagentaColor": "0.63921569 0.11372549 0.69411765",
    "ANSICyanColor": "0.17647059 0.58431373 0.45490196",
    "ANSIWhiteColor": "0.90980392 0.90980392 0.90980392",
    "ANSIBrightBlackColor": "0.34509804 0.34509804 0.34509804",
    "ANSIBrightRedColor": "0.94901961 0.14117647 0.12156863",
    "ANSIBrightGreenColor": "0.40392157 0.69411765 0.11372549",
    "ANSIBrightYellowColor": "0.69411765 0.58431373 0.11372549",
    "ANSIBrightBlueColor": "0.30980392 0.59215686 0.84313725",
    "ANSIBrightMagentaColor": "0.63921569 0.11372549 0.69411765",
    "ANSIBrightCyanColor": "0.17647059 0.58431373 0.45490196",
    "ANSIBrightWhiteColor": "0.97254902 0.97254902 0.97254902",
    "BackgroundColor": "0.12156863 0.12549020 0.13333333",
    "TextColor": "0.63921569 0.63921569 0.63921569",
    "TextBoldColor": "0.63921569 0.63921569 0.63921569",
    "CursorColor": "0.63921569 0.63921569 0.63921569",
    "SelectionColor": "0.26666667 0.25490196 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Spacemacs"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Spacemacs.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
