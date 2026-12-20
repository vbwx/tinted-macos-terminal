#!/usr/bin/python3
# Primer Dark Dimmed for macOS Terminal
# License: MIT
# Scheme author: Jimmy Lin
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
    "ANSIBlackColor": "0.21568627 0.24313725 0.27843137",
    "ANSIRedColor": "0.95686275 0.43921569 0.40392157",
    "ANSIGreenColor": "0.34117647 0.67058824 0.35294118",
    "ANSIYellowColor": "0.77647059 0.56470588 0.14901961",
    "ANSIBlueColor": "0.32549020 0.60784314 0.96078431",
    "ANSIMagentaColor": "0.88627451 0.45882353 0.67843137",
    "ANSICyanColor": "0.58823529 0.81568627 1.00000000",
    "ANSIWhiteColor": "0.67843137 0.72941176 0.78039216",
    "ANSIBrightBlackColor": "0.32941176 0.36470588 0.40784314",
    "ANSIBrightRedColor": "0.95686275 0.43921569 0.40392157",
    "ANSIBrightGreenColor": "0.34117647 0.67058824 0.35294118",
    "ANSIBrightYellowColor": "0.77647059 0.56470588 0.14901961",
    "ANSIBrightBlueColor": "0.32549020 0.60784314 0.96078431",
    "ANSIBrightMagentaColor": "0.88627451 0.45882353 0.67843137",
    "ANSIBrightCyanColor": "0.58823529 0.81568627 1.00000000",
    "ANSIBrightWhiteColor": "0.80392157 0.85098039 0.89803922",
    "BackgroundColor": "0.10980392 0.12941176 0.15686275",
    "TextColor": "0.56470588 0.61568627 0.67058824",
    "TextBoldColor": "0.56470588 0.61568627 0.67058824",
    "CursorColor": "0.56470588 0.61568627 0.67058824",
    "SelectionColor": "0.26666667 0.29803922 0.33725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Primer Dark Dimmed"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Primer Dark Dimmed.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
