#!/usr/bin/python3
# Tokyo Night Storm for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball, based on Tokyo Night by enkia (https://github.com/enkia/tokyo-night-vscode-theme)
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
    "ANSIBlackColor": "0.08627451 0.08627451 0.11764706",
    "ANSIRedColor": "0.75294118 0.79215686 0.96078431",
    "ANSIGreenColor": "0.61960784 0.80784314 0.41568627",
    "ANSIYellowColor": "0.05098039 0.72549020 0.84313725",
    "ANSIBlueColor": "0.16470588 0.76470588 0.87058824",
    "ANSIMagentaColor": "0.73333333 0.60392157 0.96862745",
    "ANSICyanColor": "0.70588235 0.97647059 0.97254902",
    "ANSIWhiteColor": "0.79607843 0.80000000 0.81960784",
    "ANSIBrightBlackColor": "0.26666667 0.29411765 0.41568627",
    "ANSIBrightRedColor": "1.00000000 0.47843137 0.57647059",
    "ANSIBrightGreenColor": "0.45098039 0.85490196 0.79215686",
    "ANSIBrightYellowColor": "1.00000000 0.61960784 0.39215686",
    "ANSIBrightBlueColor": "0.53725490 0.86666667 1.00000000",
    "ANSIBrightMagentaColor": "0.73333333 0.60392157 0.96862745",
    "ANSIBrightCyanColor": "0.49019608 0.81176471 1.00000000",
    "ANSIBrightWhiteColor": "0.83529412 0.83921569 0.85882353",
    "BackgroundColor": "0.14117647 0.15686275 0.23137255",
    "TextColor": "0.66274510 0.69411765 0.83921569",
    "TextBoldColor": "0.66274510 0.69411765 0.83921569",
    "CursorColor": "0.66274510 0.69411765 0.83921569",
    "SelectionColor": "0.20392157 0.22745098 0.32156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tokyo Night Storm"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tokyo Night Storm.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
