#!/usr/bin/python3
# Bosque for macOS Terminal
# License: MIT
# Scheme author: Teshre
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
    "ANSIBlackColor": "0.08627451 0.12941176 0.10196078",
    "ANSIRedColor": "0.88627451 0.43921569 0.41568627",
    "ANSIGreenColor": "0.43529412 0.77254902 0.43137255",
    "ANSIYellowColor": "0.78431373 0.72156863 0.29019608",
    "ANSIBlueColor": "0.42745098 0.68235294 0.61960784",
    "ANSIMagentaColor": "0.72156863 0.58039216 0.81568627",
    "ANSICyanColor": "0.37254902 0.81568627 0.72156863",
    "ANSIWhiteColor": "0.85490196 0.92156863 0.85490196",
    "ANSIBrightBlackColor": "0.36078431 0.43137255 0.36862745",
    "ANSIBrightRedColor": "0.88627451 0.43921569 0.41568627",
    "ANSIBrightGreenColor": "0.43529412 0.77254902 0.43137255",
    "ANSIBrightYellowColor": "0.78431373 0.72156863 0.29019608",
    "ANSIBrightBlueColor": "0.42745098 0.68235294 0.61960784",
    "ANSIBrightMagentaColor": "0.72156863 0.58039216 0.81568627",
    "ANSIBrightCyanColor": "0.37254902 0.81568627 0.72156863",
    "ANSIBrightWhiteColor": "0.89411765 0.94117647 0.88627451",
    "BackgroundColor": "0.05490196 0.07843137 0.06274510",
    "TextColor": "0.81176471 0.89803922 0.82352941",
    "TextBoldColor": "0.81176471 0.89803922 0.82352941",
    "CursorColor": "0.81176471 0.89803922 0.82352941",
    "SelectionColor": "0.11764706 0.18823529 0.13725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Bosque"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Bosque.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
