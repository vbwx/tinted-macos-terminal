#!/usr/bin/python3
# Solarized Dark Patched for macOS Terminal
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
    "ANSIBlackColor": "0.00000000 0.15294118 0.19215686",
    "ANSIRedColor": "0.81568627 0.10588235 0.14117647",
    "ANSIGreenColor": "0.44705882 0.53725490 0.01960784",
    "ANSIYellowColor": "0.43921569 0.50588235 0.51372549",
    "ANSIBlueColor": "0.12549020 0.45882353 0.78039216",
    "ANSIMagentaColor": "0.77647059 0.10588235 0.43137255",
    "ANSICyanColor": "0.14509804 0.56862745 0.52156863",
    "ANSIWhiteColor": "0.91372549 0.88627451 0.79607843",
    "ANSIBrightBlackColor": "0.43137255 0.48627451 0.48235294",
    "ANSIBrightRedColor": "0.74117647 0.21176471 0.07058824",
    "ANSIBrightGreenColor": "0.27450980 0.35294118 0.38039216",
    "ANSIBrightYellowColor": "0.32156863 0.40392157 0.43529412",
    "ANSIBrightBlueColor": "0.43921569 0.50588235 0.51372549",
    "ANSIBrightMagentaColor": "0.34509804 0.33725490 0.72549020",
    "ANSIBrightCyanColor": "0.50588235 0.56470588 0.56078431",
    "ANSIBrightWhiteColor": "0.98823529 0.95686275 0.86274510",
    "BackgroundColor": "0.00000000 0.11764706 0.14901961",
    "TextColor": "0.75294118 0.75294118 0.69019608",
    "TextBoldColor": "0.75294118 0.75294118 0.69019608",
    "CursorColor": "0.75294118 0.75294118 0.69019608",
    "SelectionColor": "0.27450980 0.35294118 0.38039216"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Solarized Dark Patched"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Solarized Dark Patched.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
