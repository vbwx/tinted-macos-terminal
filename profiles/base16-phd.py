#!/usr/bin/python3
# PhD for macOS Terminal
# License: MIT
# Scheme author: Hennig Hasemann (http://leetless.de/vim.html)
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
    "ANSIBlackColor": "0.16470588 0.20392157 0.28235294",
    "ANSIRedColor": "0.81568627 0.45098039 0.27450980",
    "ANSIGreenColor": "0.60000000 0.74901961 0.32156863",
    "ANSIYellowColor": "0.98431373 0.83137255 0.38039216",
    "ANSIBlueColor": "0.32156863 0.60000000 0.74901961",
    "ANSIMagentaColor": "0.60000000 0.53725490 0.80000000",
    "ANSICyanColor": "0.44705882 0.72549020 0.74901961",
    "ANSIWhiteColor": "0.85882353 0.86666667 0.87843137",
    "ANSIBrightBlackColor": "0.44313725 0.47058824 0.52156863",
    "ANSIBrightRedColor": "0.81568627 0.45098039 0.27450980",
    "ANSIBrightGreenColor": "0.60000000 0.74901961 0.32156863",
    "ANSIBrightYellowColor": "0.98431373 0.83137255 0.38039216",
    "ANSIBrightBlueColor": "0.32156863 0.60000000 0.74901961",
    "ANSIBrightMagentaColor": "0.60000000 0.53725490 0.80000000",
    "ANSIBrightCyanColor": "0.44705882 0.72549020 0.74901961",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.02352941 0.07058824 0.16078431",
    "TextColor": "0.72156863 0.73333333 0.76078431",
    "TextBoldColor": "0.72156863 0.73333333 0.76078431",
    "CursorColor": "0.72156863 0.73333333 0.76078431",
    "SelectionColor": "0.30196078 0.33725490 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "PhD"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "PhD.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
