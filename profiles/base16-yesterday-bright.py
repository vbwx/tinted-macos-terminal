#!/usr/bin/python3
# Yesterday Bright for macOS Terminal
# License: MIT
# Scheme author: FroZnShiva (https://github.com/FroZnShiva)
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
    "ANSIBlackColor": "0.30980392 0.35686275 0.40000000",
    "ANSIRedColor": "0.83529412 0.30588235 0.32549020",
    "ANSIGreenColor": "0.72549020 0.79215686 0.29019608",
    "ANSIYellowColor": "0.90588235 0.77254902 0.27843137",
    "ANSIBlueColor": "0.47843137 0.65098039 0.85490196",
    "ANSIMagentaColor": "0.76470588 0.59215686 0.84705882",
    "ANSICyanColor": "0.43921569 0.75294118 0.69411765",
    "ANSIWhiteColor": "0.93725490 0.94509804 0.96078431",
    "ANSIBrightBlackColor": "0.65490196 0.67843137 0.72941176",
    "ANSIBrightRedColor": "0.83529412 0.30588235 0.32549020",
    "ANSIBrightGreenColor": "0.72549020 0.79215686 0.29019608",
    "ANSIBrightYellowColor": "0.90588235 0.77254902 0.27843137",
    "ANSIBrightBlueColor": "0.47843137 0.65098039 0.85490196",
    "ANSIBrightMagentaColor": "0.76470588 0.59215686 0.84705882",
    "ANSIBrightCyanColor": "0.43921569 0.75294118 0.69411765",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.20392157 0.23921569 0.27450980",
    "TextColor": "0.87450980 0.88235294 0.90980392",
    "TextBoldColor": "0.87450980 0.88235294 0.90980392",
    "CursorColor": "0.87450980 0.88235294 0.90980392",
    "SelectionColor": "0.39607843 0.45098039 0.49411765"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Yesterday Bright"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Yesterday Bright.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
