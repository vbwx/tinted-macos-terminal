#!/usr/bin/python3
# Flexoki Light for macOS Terminal
# License: MIT
# Scheme author: Steph Ango (https://github.com/kepano/flexoki)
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
    "ANSIBlackColor": "0.94901961 0.94117647 0.89803922",
    "ANSIRedColor": "0.68627451 0.18823529 0.16078431",
    "ANSIGreenColor": "0.40000000 0.50196078 0.04313725",
    "ANSIYellowColor": "0.67843137 0.51372549 0.00392157",
    "ANSIBlueColor": "0.12549020 0.36862745 0.65098039",
    "ANSIMagentaColor": "0.36862745 0.25098039 0.61568627",
    "ANSICyanColor": "0.14117647 0.51372549 0.48235294",
    "ANSIWhiteColor": "0.15686275 0.15294118 0.14901961",
    "ANSIBrightBlackColor": "0.80784314 0.80392157 0.76470588",
    "ANSIBrightRedColor": "0.68627451 0.18823529 0.16078431",
    "ANSIBrightGreenColor": "0.40000000 0.50196078 0.04313725",
    "ANSIBrightYellowColor": "0.67843137 0.51372549 0.00392157",
    "ANSIBrightBlueColor": "0.12549020 0.36862745 0.65098039",
    "ANSIBrightMagentaColor": "0.36862745 0.25098039 0.61568627",
    "ANSIBrightCyanColor": "0.14117647 0.51372549 0.48235294",
    "ANSIBrightWhiteColor": "0.06274510 0.05882353 0.05882353",
    "BackgroundColor": "1.00000000 0.98823529 0.94117647",
    "TextColor": "0.25098039 0.24313725 0.23529412",
    "TextBoldColor": "0.25098039 0.24313725 0.23529412",
    "CursorColor": "0.25098039 0.24313725 0.23529412",
    "SelectionColor": "0.90196078 0.89411765 0.85098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Flexoki Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Flexoki Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
