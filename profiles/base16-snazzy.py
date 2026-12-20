#!/usr/bin/python3
# Snazzy for macOS Terminal
# License: MIT
# Scheme author: Chawye Hsu (https://github.com/chawyehsu), based on Hyper Snazzy Theme (https://github.com/sindresorhus/hyper-snazzy)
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
    "ANSIBlackColor": "0.20392157 0.20784314 0.24313725",
    "ANSIRedColor": "1.00000000 0.36078431 0.34117647",
    "ANSIGreenColor": "0.35294118 0.96862745 0.55686275",
    "ANSIYellowColor": "0.95294118 0.97647059 0.61568627",
    "ANSIBlueColor": "0.34117647 0.78039216 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.41568627 0.75686275",
    "ANSICyanColor": "0.60392157 0.92941176 0.99607843",
    "ANSIWhiteColor": "0.93725490 0.94117647 0.92156863",
    "ANSIBrightBlackColor": "0.47058824 0.47058824 0.49411765",
    "ANSIBrightRedColor": "1.00000000 0.36078431 0.34117647",
    "ANSIBrightGreenColor": "0.35294118 0.96862745 0.55686275",
    "ANSIBrightYellowColor": "0.95294118 0.97647059 0.61568627",
    "ANSIBrightBlueColor": "0.34117647 0.78039216 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.41568627 0.75686275",
    "ANSIBrightCyanColor": "0.60392157 0.92941176 0.99607843",
    "ANSIBrightWhiteColor": "0.94509804 0.94509804 0.94117647",
    "BackgroundColor": "0.15686275 0.16470588 0.21176471",
    "TextColor": "0.88627451 0.89411765 0.89803922",
    "TextBoldColor": "0.88627451 0.89411765 0.89803922",
    "CursorColor": "0.88627451 0.89411765 0.89803922",
    "SelectionColor": "0.26274510 0.27058824 0.30980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Snazzy"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Snazzy.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
