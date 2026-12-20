#!/usr/bin/python3
# Deep Oceanic Next for macOS Terminal
# License: MIT
# Scheme author: spearkkk (https://github.com/spearkkk)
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
    "ANSIBlackColor": "0.00000000 0.16078431 0.19215686",
    "ANSIRedColor": "0.82745098 0.27450980 0.30196078",
    "ANSIGreenColor": "0.38823529 0.71764706 0.51764706",
    "ANSIYellowColor": "0.95294118 0.72156863 0.38823529",
    "ANSIBlueColor": "0.33725490 0.54901961 0.81176471",
    "ANSIMagentaColor": "0.54509804 0.40000000 0.83921569",
    "ANSICyanColor": "0.30980392 0.71764706 0.68235294",
    "ANSIWhiteColor": "0.87843137 0.91372549 0.93725490",
    "ANSIBrightBlackColor": "0.00000000 0.28235294 0.32156863",
    "ANSIBrightRedColor": "1.00000000 0.40000000 0.43921569",
    "ANSIBrightGreenColor": "0.44705882 0.88235294 0.65098039",
    "ANSIBrightYellowColor": "1.00000000 0.87843137 0.54117647",
    "ANSIBrightBlueColor": "0.36078431 0.68235294 1.00000000",
    "ANSIBrightMagentaColor": "0.71764706 0.53333333 1.00000000",
    "ANSIBrightCyanColor": "0.30196078 0.89019608 0.89019608",
    "ANSIBrightWhiteColor": "0.94901961 0.96862745 0.97647059",
    "BackgroundColor": "0.00000000 0.10980392 0.12156863",
    "TextColor": "0.83137255 0.88235294 0.90980392",
    "TextBoldColor": "0.83137255 0.88235294 0.90980392",
    "CursorColor": "0.83137255 0.88235294 0.90980392",
    "SelectionColor": "0.00000000 0.21176471 0.25098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Deep Oceanic Next"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Deep Oceanic Next.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
