#!/usr/bin/python3
# Spacedust for macOS Terminal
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
    "ANSIBlackColor": "0.43137255 0.32156863 0.27450980",
    "ANSIRedColor": "0.89019608 0.35294118 0.00000000",
    "ANSIGreenColor": "0.36078431 0.67058824 0.58823529",
    "ANSIYellowColor": "0.40392157 0.62745098 0.80392157",
    "ANSIBlueColor": "0.05490196 0.32941176 0.54509804",
    "ANSIMagentaColor": "0.89019608 0.35294118 0.00000000",
    "ANSICyanColor": "0.02352941 0.68627451 0.78039216",
    "ANSIWhiteColor": "0.94117647 0.94509804 0.80784314",
    "ANSIBrightBlackColor": "0.53725490 0.45882353 0.34509804",
    "ANSIBrightRedColor": "1.00000000 0.54117647 0.22352941",
    "ANSIBrightGreenColor": "0.67843137 0.79215686 0.72156863",
    "ANSIBrightYellowColor": "1.00000000 0.78039216 0.46666667",
    "ANSIBrightBlueColor": "0.40392157 0.62745098 0.80392157",
    "ANSIBrightMagentaColor": "1.00000000 0.54117647 0.22352941",
    "ANSIBrightCyanColor": "0.51372549 0.65098039 0.70196078",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 0.94117647",
    "BackgroundColor": "0.03921569 0.11764706 0.14117647",
    "TextColor": "0.80392157 0.78039216 0.65098039",
    "TextBoldColor": "0.80392157 0.78039216 0.65098039",
    "CursorColor": "0.80392157 0.78039216 0.65098039",
    "SelectionColor": "0.40392157 0.29803922 0.19215686"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Spacedust"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Spacedust.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
