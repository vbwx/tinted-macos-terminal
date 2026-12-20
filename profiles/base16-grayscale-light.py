#!/usr/bin/python3
# Grayscale Light for macOS Terminal
# License: MIT
# Scheme author: Alexandre Gavioli (https://github.com/Alexx2/)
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
    "ANSIBlackColor": "0.89019608 0.89019608 0.89019608",
    "ANSIRedColor": "0.48627451 0.48627451 0.48627451",
    "ANSIGreenColor": "0.55686275 0.55686275 0.55686275",
    "ANSIYellowColor": "0.62745098 0.62745098 0.62745098",
    "ANSIBlueColor": "0.40784314 0.40784314 0.40784314",
    "ANSIMagentaColor": "0.45490196 0.45490196 0.45490196",
    "ANSICyanColor": "0.52549020 0.52549020 0.52549020",
    "ANSIWhiteColor": "0.14509804 0.14509804 0.14509804",
    "ANSIBrightBlackColor": "0.67058824 0.67058824 0.67058824",
    "ANSIBrightRedColor": "0.48627451 0.48627451 0.48627451",
    "ANSIBrightGreenColor": "0.55686275 0.55686275 0.55686275",
    "ANSIBrightYellowColor": "0.62745098 0.62745098 0.62745098",
    "ANSIBrightBlueColor": "0.40784314 0.40784314 0.40784314",
    "ANSIBrightMagentaColor": "0.45490196 0.45490196 0.45490196",
    "ANSIBrightCyanColor": "0.52549020 0.52549020 0.52549020",
    "ANSIBrightWhiteColor": "0.06274510 0.06274510 0.06274510",
    "BackgroundColor": "0.96862745 0.96862745 0.96862745",
    "TextColor": "0.27450980 0.27450980 0.27450980",
    "TextBoldColor": "0.27450980 0.27450980 0.27450980",
    "CursorColor": "0.27450980 0.27450980 0.27450980",
    "SelectionColor": "0.72549020 0.72549020 0.72549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Grayscale Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Grayscale Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
