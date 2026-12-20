#!/usr/bin/python3
# Zenbones for macOS Terminal
# License: MIT
# Scheme author: mcchrish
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
    "ANSIBlackColor": "0.87058824 0.43137255 0.48627451",
    "ANSIRedColor": "0.23921569 0.21960784 0.22352941",
    "ANSIGreenColor": "0.83921569 0.54901961 0.40392157",
    "ANSIYellowColor": "0.54509804 0.68235294 0.40784314",
    "ANSIBlueColor": "0.81176471 0.52549020 0.75686275",
    "ANSIMagentaColor": "0.39607843 0.72156863 0.75686275",
    "ANSICyanColor": "0.38039216 0.67058824 0.85490196",
    "ANSIWhiteColor": "0.40000000 0.64705882 0.67843137",
    "ANSIBrightBlackColor": "0.71764706 0.49411765 0.39215686",
    "ANSIBrightRedColor": "0.23921569 0.21960784 0.22352941",
    "ANSIBrightGreenColor": "0.83921569 0.54901961 0.40392157",
    "ANSIBrightYellowColor": "0.54509804 0.68235294 0.40784314",
    "ANSIBrightBlueColor": "0.81176471 0.52549020 0.75686275",
    "ANSIBrightMagentaColor": "0.39607843 0.72156863 0.75686275",
    "ANSIBrightCyanColor": "0.38039216 0.67058824 0.85490196",
    "ANSIBrightWhiteColor": "0.73333333 0.73333333 0.73333333",
    "BackgroundColor": "0.09803922 0.09803922 0.09803922",
    "TextColor": "0.69803922 0.47450980 0.65490196",
    "TextBoldColor": "0.69803922 0.47450980 0.65490196",
    "CursorColor": "0.69803922 0.47450980 0.65490196",
    "SelectionColor": "0.50588235 0.60784314 0.41176471"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Zenbones"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Zenbones.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
