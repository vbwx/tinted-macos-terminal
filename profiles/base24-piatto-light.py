#!/usr/bin/python3
# Piatto Light for macOS Terminal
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
    "ANSIBlackColor": "0.94509804 0.94509804 0.94509804",
    "ANSIRedColor": "0.69803922 0.21568627 0.44313725",
    "ANSIGreenColor": "0.40000000 0.47058824 0.11764706",
    "ANSIYellowColor": "0.80392157 0.64313725 0.20392157",
    "ANSIBlueColor": "0.23529412 0.36862745 0.65882353",
    "ANSIMagentaColor": "0.64313725 0.32941176 0.69803922",
    "ANSICyanColor": "0.11764706 0.47058824 0.47058824",
    "ANSIWhiteColor": "0.25490196 0.25490196 0.25490196",
    "ANSIBrightBlackColor": "0.75686275 0.75686275 0.75686275",
    "ANSIBrightRedColor": "0.85882353 0.20000000 0.39607843",
    "ANSIBrightGreenColor": "0.50980392 0.58039216 0.16078431",
    "ANSIBrightYellowColor": "0.80392157 0.43529412 0.20392157",
    "ANSIBrightBlueColor": "0.23529412 0.36862745 0.65882353",
    "ANSIBrightMagentaColor": "0.64313725 0.32941176 0.69803922",
    "ANSIBrightCyanColor": "0.09019608 0.36862745 0.36862745",
    "ANSIBrightWhiteColor": "0.12941176 0.12941176 0.12941176",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.31764706 0.31764706 0.31764706",
    "TextBoldColor": "0.31764706 0.31764706 0.31764706",
    "CursorColor": "0.31764706 0.31764706 0.31764706",
    "SelectionColor": "0.88235294 0.88235294 0.88235294"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Piatto Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Piatto Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
