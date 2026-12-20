#!/usr/bin/python3
# Atelier Seaside Light for macOS Terminal
# License: MIT
# Scheme author: Bram de Haan (http://atelierbramdehaan.nl)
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
    "ANSIBlackColor": "0.81176471 0.90980392 0.81176471",
    "ANSIRedColor": "0.90196078 0.09803922 0.23529412",
    "ANSIGreenColor": "0.16078431 0.63921569 0.16078431",
    "ANSIYellowColor": "0.59607843 0.59607843 0.10588235",
    "ANSIBlueColor": "0.23921569 0.38431373 0.96078431",
    "ANSIMagentaColor": "0.67843137 0.16862745 0.93333333",
    "ANSICyanColor": "0.09803922 0.60000000 0.70196078",
    "ANSIWhiteColor": "0.14117647 0.16078431 0.14117647",
    "ANSIBrightBlackColor": "0.50196078 0.60000000 0.50196078",
    "ANSIBrightRedColor": "0.90196078 0.09803922 0.23529412",
    "ANSIBrightGreenColor": "0.16078431 0.63921569 0.16078431",
    "ANSIBrightYellowColor": "0.59607843 0.59607843 0.10588235",
    "ANSIBrightBlueColor": "0.23921569 0.38431373 0.96078431",
    "ANSIBrightMagentaColor": "0.67843137 0.16862745 0.93333333",
    "ANSIBrightCyanColor": "0.09803922 0.60000000 0.70196078",
    "ANSIBrightWhiteColor": "0.07450980 0.08235294 0.07450980",
    "BackgroundColor": "0.95686275 0.98431373 0.95686275",
    "TextColor": "0.36862745 0.43137255 0.36862745",
    "TextBoldColor": "0.36862745 0.43137255 0.36862745",
    "CursorColor": "0.36862745 0.43137255 0.36862745",
    "SelectionColor": "0.54901961 0.65098039 0.54901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Seaside Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Seaside Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
