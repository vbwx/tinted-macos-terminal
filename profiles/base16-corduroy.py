#!/usr/bin/python3
# Corduroy for macOS Terminal
# License: MIT
# Scheme author: taysatte (https://github.com/taysatte)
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
    "ANSIBlackColor": "0.14901961 0.11764706 0.16470588",
    "ANSIRedColor": "0.87843137 0.38431373 0.47058824",
    "ANSIGreenColor": "0.29411765 0.52549020 0.52549020",
    "ANSIYellowColor": "0.92941176 0.70196078 0.57254902",
    "ANSIBlueColor": "0.82352941 0.49803922 0.56862745",
    "ANSIMagentaColor": "0.76078431 0.52156863 0.69803922",
    "ANSICyanColor": "0.91372549 0.61568627 0.56470588",
    "ANSIWhiteColor": "0.80392157 0.78431373 0.81568627",
    "ANSIBrightBlackColor": "0.43529412 0.38823529 0.45098039",
    "ANSIBrightRedColor": "0.87843137 0.38431373 0.47058824",
    "ANSIBrightGreenColor": "0.29411765 0.52549020 0.52549020",
    "ANSIBrightYellowColor": "0.92941176 0.70196078 0.57254902",
    "ANSIBrightBlueColor": "0.82352941 0.49803922 0.56862745",
    "ANSIBrightMagentaColor": "0.76078431 0.52156863 0.69803922",
    "ANSIBrightCyanColor": "0.91372549 0.61568627 0.56470588",
    "ANSIBrightWhiteColor": "0.31372549 0.27843137 0.34117647",
    "BackgroundColor": "0.11372549 0.09803922 0.12549020",
    "TextColor": "0.80392157 0.78431373 0.81568627",
    "TextBoldColor": "0.80392157 0.78431373 0.81568627",
    "CursorColor": "0.80392157 0.78431373 0.81568627",
    "SelectionColor": "0.18039216 0.14509804 0.20000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Corduroy"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Corduroy.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
