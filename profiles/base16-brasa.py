#!/usr/bin/python3
# Brasa for macOS Terminal
# License: MIT
# Scheme author: Teshre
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
    "ANSIBlackColor": "0.16862745 0.10980392 0.07843137",
    "ANSIRedColor": "0.94901961 0.40784314 0.35294118",
    "ANSIGreenColor": "0.72156863 0.76078431 0.29019608",
    "ANSIYellowColor": "0.94117647 0.69803922 0.22745098",
    "ANSIBlueColor": "0.60392157 0.65098039 0.87843137",
    "ANSIMagentaColor": "0.90196078 0.54117647 0.63529412",
    "ANSICyanColor": "0.41960784 0.78431373 0.72156863",
    "ANSIWhiteColor": "0.96470588 0.88235294 0.80000000",
    "ANSIBrightBlackColor": "0.47843137 0.38039216 0.31372549",
    "ANSIBrightRedColor": "0.94901961 0.40784314 0.35294118",
    "ANSIBrightGreenColor": "0.72156863 0.76078431 0.29019608",
    "ANSIBrightYellowColor": "0.94117647 0.69803922 0.22745098",
    "ANSIBrightBlueColor": "0.60392157 0.65098039 0.87843137",
    "ANSIBrightMagentaColor": "0.90196078 0.54117647 0.63529412",
    "ANSIBrightCyanColor": "0.41960784 0.78431373 0.72156863",
    "ANSIBrightWhiteColor": "0.98431373 0.91764706 0.84705882",
    "BackgroundColor": "0.10196078 0.05882353 0.03921569",
    "TextColor": "0.94117647 0.84705882 0.75294118",
    "TextBoldColor": "0.94117647 0.84705882 0.75294118",
    "CursorColor": "0.94117647 0.84705882 0.75294118",
    "SelectionColor": "0.27058824 0.14901961 0.10196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Brasa"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Brasa.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
