#!/usr/bin/python3
# Fideloper for macOS Terminal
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
    "ANSIBlackColor": "0.15686275 0.18431373 0.19607843",
    "ANSIRedColor": "0.79215686 0.11372549 0.17254902",
    "ANSIGreenColor": "0.92941176 0.71764706 0.67058824",
    "ANSIYellowColor": "0.48627451 0.51764706 0.76862745",
    "ANSIBlueColor": "0.18039216 0.47058824 0.75686275",
    "ANSIMagentaColor": "0.75294118 0.13333333 0.43137255",
    "ANSICyanColor": "0.18823529 0.56862745 0.52156863",
    "ANSIWhiteColor": "0.91372549 0.88627451 0.80392157",
    "ANSIBrightBlackColor": "0.25490196 0.31372549 0.31372549",
    "ANSIBrightRedColor": "0.82745098 0.37254902 0.35294118",
    "ANSIBrightGreenColor": "0.82745098 0.37254902 0.35294118",
    "ANSIBrightYellowColor": "0.65882353 0.39607843 0.44313725",
    "ANSIBrightBlueColor": "0.48627451 0.51764706 0.76862745",
    "ANSIBrightMagentaColor": "0.35686275 0.36470588 0.69803922",
    "ANSIBrightCyanColor": "0.50588235 0.56470588 0.56078431",
    "ANSIBrightWhiteColor": "0.98823529 0.95686275 0.87058824",
    "BackgroundColor": "0.15686275 0.18431373 0.19607843",
    "TextColor": "0.69411765 0.69411765 0.63921569",
    "TextBoldColor": "0.69411765 0.69411765 0.63921569",
    "CursorColor": "0.69411765 0.69411765 0.63921569",
    "SelectionColor": "0.03529412 0.12549020 0.15294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Fideloper"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Fideloper.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
