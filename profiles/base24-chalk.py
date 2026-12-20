#!/usr/bin/python3
# Chalk for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.12549020 0.12549020 0.12549020",
    "ANSIRedColor": "0.98039216 0.52156863 0.61176471",
    "ANSIGreenColor": "0.63137255 0.73333333 0.32941176",
    "ANSIYellowColor": "0.86666667 0.69803922 0.43529412",
    "ANSIBlueColor": "0.35294118 0.72549020 0.92941176",
    "ANSIMagentaColor": "0.85882353 0.56078431 0.91764706",
    "ANSICyanColor": "0.06274510 0.73725490 0.67843137",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.31372549 0.31372549 0.31372549",
    "ANSIBrightRedColor": "0.98431373 0.62352941 0.69411765",
    "ANSIBrightGreenColor": "0.67450980 0.76078431 0.40392157",
    "ANSIBrightYellowColor": "0.92941176 0.66274510 0.52941176",
    "ANSIBrightBlueColor": "0.43529412 0.76078431 0.93725490",
    "ANSIBrightMagentaColor": "0.88235294 0.63921569 0.93333333",
    "ANSIBrightCyanColor": "0.07058824 0.81176471 0.75294118",
    "ANSIBrightWhiteColor": "0.96078431 0.96078431 0.96078431",
    "BackgroundColor": "0.08235294 0.08235294 0.08235294",
    "TextColor": "0.81568627 0.81568627 0.81568627",
    "TextBoldColor": "0.81568627 0.81568627 0.81568627",
    "CursorColor": "0.81568627 0.81568627 0.81568627",
    "SelectionColor": "0.18823529 0.18823529 0.18823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Chalk"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Chalk.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
