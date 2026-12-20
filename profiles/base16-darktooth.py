#!/usr/bin/python3
# Darktooth for macOS Terminal
# License: MIT
# Scheme author: Jason Milkins (https://github.com/jasonm23)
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
    "ANSIBlackColor": "0.19607843 0.18823529 0.18431373",
    "ANSIRedColor": "0.98431373 0.32941176 0.24705882",
    "ANSIGreenColor": "0.58431373 0.75294118 0.52156863",
    "ANSIYellowColor": "0.98039216 0.75294118 0.23137255",
    "ANSIBlueColor": "0.05098039 0.40000000 0.47058824",
    "ANSIMagentaColor": "0.56078431 0.27450980 0.45098039",
    "ANSICyanColor": "0.54509804 0.64705882 0.60784314",
    "ANSIWhiteColor": "0.83529412 0.76862745 0.63137255",
    "ANSIBrightBlackColor": "0.40000000 0.36078431 0.32941176",
    "ANSIBrightRedColor": "0.98431373 0.32941176 0.24705882",
    "ANSIBrightGreenColor": "0.58431373 0.75294118 0.52156863",
    "ANSIBrightYellowColor": "0.98039216 0.75294118 0.23137255",
    "ANSIBrightBlueColor": "0.05098039 0.40000000 0.47058824",
    "ANSIBrightMagentaColor": "0.56078431 0.27450980 0.45098039",
    "ANSIBrightCyanColor": "0.54509804 0.64705882 0.60784314",
    "ANSIBrightWhiteColor": "0.99215686 0.95686275 0.75686275",
    "BackgroundColor": "0.11372549 0.12549020 0.12941176",
    "TextColor": "0.65882353 0.60000000 0.51764706",
    "TextBoldColor": "0.65882353 0.60000000 0.51764706",
    "CursorColor": "0.65882353 0.60000000 0.51764706",
    "SelectionColor": "0.31372549 0.28627451 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Darktooth"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Darktooth.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
