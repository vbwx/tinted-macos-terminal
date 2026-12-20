#!/usr/bin/python3
# Serendipity Morning for macOS Terminal
# License: MIT
# Scheme author: Micheal Andreuzza (https://michaelandreuzza.com/)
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
    "ANSIBlackColor": "0.91764706 0.92156863 0.93333333",
    "ANSIRedColor": "0.76078431 0.35294118 0.30196078",
    "ANSIGreenColor": "0.18431373 0.47843137 0.67058824",
    "ANSIYellowColor": "0.47058824 0.37254902 0.81568627",
    "ANSIBlueColor": "0.38431373 0.53333333 0.84705882",
    "ANSIMagentaColor": "0.47058824 0.37254902 0.81568627",
    "ANSICyanColor": "0.89803922 0.52549020 0.47058824",
    "ANSIWhiteColor": "0.24705882 0.26274510 0.38823529",
    "ANSIBrightBlackColor": "0.42745098 0.44705882 0.58823529",
    "ANSIBrightRedColor": "0.76078431 0.35294118 0.30196078",
    "ANSIBrightGreenColor": "0.18431373 0.47843137 0.67058824",
    "ANSIBrightYellowColor": "0.47058824 0.37254902 0.81568627",
    "ANSIBrightBlueColor": "0.38431373 0.53333333 0.84705882",
    "ANSIBrightMagentaColor": "0.47058824 0.37254902 0.81568627",
    "ANSIBrightCyanColor": "0.89803922 0.52549020 0.47058824",
    "ANSIBrightWhiteColor": "0.96470588 0.96862745 0.98431373",
    "BackgroundColor": "0.96470588 0.96862745 0.98431373",
    "TextColor": "0.24705882 0.26274510 0.38823529",
    "TextBoldColor": "0.24705882 0.26274510 0.38823529",
    "CursorColor": "0.24705882 0.26274510 0.38823529",
    "SelectionColor": "0.91764706 0.92156863 0.93333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Serendipity Morning"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Serendipity Morning.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
