#!/usr/bin/python3
# Bluloco Light for macOS Terminal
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
    "ANSIBlackColor": "0.79607843 0.80000000 0.83137255",
    "ANSIRedColor": "0.78431373 0.05098039 0.25490196",
    "ANSIGreenColor": "0.12549020 0.53333333 0.22352941",
    "ANSIYellowColor": "0.06274510 0.52156863 0.85098039",
    "ANSIBlueColor": "0.11372549 0.26666667 0.86666667",
    "ANSIMagentaColor": "0.42745098 0.10588235 0.92941176",
    "ANSICyanColor": "0.11764706 0.30196078 0.47843137",
    "ANSIWhiteColor": "0.00000000 0.00000000 0.00000000",
    "ANSIBrightBlackColor": "0.65098039 0.65490196 0.68235294",
    "ANSIBrightRedColor": "0.98431373 0.28627451 0.42745098",
    "ANSIBrightGreenColor": "0.20392157 0.69803922 0.32549020",
    "ANSIBrightYellowColor": "0.71764706 0.57647059 0.14901961",
    "ANSIBrightBlueColor": "0.06274510 0.52156863 0.85098039",
    "ANSIBrightMagentaColor": "0.75294118 0.04705882 0.69803922",
    "ANSIBrightCyanColor": "0.35294118 0.49803922 0.67450980",
    "ANSIBrightWhiteColor": "0.10980392 0.11372549 0.12941176",
    "BackgroundColor": "0.96862745 0.96862745 0.96862745",
    "TextColor": "0.21960784 0.21960784 0.22745098",
    "TextBoldColor": "0.21960784 0.21960784 0.22745098",
    "CursorColor": "0.21960784 0.21960784 0.22745098",
    "SelectionColor": "0.86666667 0.87058824 0.90980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Bluloco Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Bluloco Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
