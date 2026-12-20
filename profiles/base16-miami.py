#!/usr/bin/python3
# Miami for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.06666667 0.06666667 0.07058824",
    "ANSIRedColor": "1.00000000 0.29803922 0.54509804",
    "ANSIGreenColor": "0.49803922 1.00000000 0.83137255",
    "ANSIYellowColor": "1.00000000 0.84705882 0.29803922",
    "ANSIBlueColor": "0.00000000 1.00000000 0.65882353",
    "ANSIMagentaColor": "0.82745098 0.42352941 1.00000000",
    "ANSICyanColor": "0.27843137 0.81176471 1.00000000",
    "ANSIWhiteColor": "0.97647059 0.95686275 1.00000000",
    "ANSIBrightBlackColor": "0.41176471 0.40392157 0.42352941",
    "ANSIBrightRedColor": "1.00000000 0.29803922 0.54509804",
    "ANSIBrightGreenColor": "0.49803922 1.00000000 0.83137255",
    "ANSIBrightYellowColor": "1.00000000 0.84705882 0.29803922",
    "ANSIBrightBlueColor": "0.00000000 1.00000000 0.65882353",
    "ANSIBrightMagentaColor": "0.82745098 0.42352941 1.00000000",
    "ANSIBrightCyanColor": "0.27843137 0.81176471 1.00000000",
    "ANSIBrightWhiteColor": "0.96862745 0.94509804 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.96862745 0.94509804 1.00000000",
    "TextBoldColor": "0.96862745 0.94509804 1.00000000",
    "CursorColor": "0.96862745 0.94509804 1.00000000",
    "SelectionColor": "0.11764706 0.11372549 0.12156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Miami"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Miami.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
