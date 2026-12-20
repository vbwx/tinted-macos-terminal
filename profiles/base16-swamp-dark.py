#!/usr/bin/python3
# Swamp Dark for macOS Terminal
# License: MIT
# Scheme author: Masroof Maindak (https://github.com/masroof-maindak)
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
    "ANSIBlackColor": "0.22745098 0.19215686 0.14117647",
    "ANSIRedColor": "0.85882353 0.57647059 0.05098039",
    "ANSIGreenColor": "0.47843137 0.46274510 0.32549020",
    "ANSIYellowColor": "0.65882353 0.17647059 0.33725490",
    "ANSIBlueColor": "0.75686275 0.40000000 0.41960784",
    "ANSIMagentaColor": "0.56862745 0.31372549 0.42352941",
    "ANSICyanColor": "0.85882353 0.57647059 0.05098039",
    "ANSIWhiteColor": "0.92156863 0.87843137 0.73333333",
    "ANSIBrightBlackColor": "0.37254902 0.30588235 0.25490196",
    "ANSIBrightRedColor": "0.85882353 0.57647059 0.05098039",
    "ANSIBrightGreenColor": "0.47843137 0.46274510 0.32549020",
    "ANSIBrightYellowColor": "0.65882353 0.17647059 0.33725490",
    "ANSIBrightBlueColor": "0.75686275 0.40000000 0.41960784",
    "ANSIBrightMagentaColor": "0.56862745 0.31372549 0.42352941",
    "ANSIBrightCyanColor": "0.85882353 0.57647059 0.05098039",
    "ANSIBrightWhiteColor": "0.94509804 0.91372549 0.81568627",
    "BackgroundColor": "0.14117647 0.12549020 0.08235294",
    "TextColor": "0.82352941 0.76470588 0.64313725",
    "TextBoldColor": "0.82352941 0.76470588 0.64313725",
    "CursorColor": "0.82352941 0.76470588 0.64313725",
    "SelectionColor": "0.30196078 0.24705882 0.19607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Swamp Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Swamp Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
