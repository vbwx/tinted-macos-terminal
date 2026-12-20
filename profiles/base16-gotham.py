#!/usr/bin/python3
# Gotham for macOS Terminal
# License: MIT
# Scheme author: Andrea Leopardi (arranged by Brett Jones)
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
    "ANSIBlackColor": "0.06666667 0.08235294 0.10980392",
    "ANSIRedColor": "0.76078431 0.19215686 0.15294118",
    "ANSIGreenColor": "0.20000000 0.52156863 0.61960784",
    "ANSIYellowColor": "0.92941176 0.70588235 0.26274510",
    "ANSIBlueColor": "0.09803922 0.32941176 0.40000000",
    "ANSIMagentaColor": "0.53333333 0.54901961 0.65098039",
    "ANSICyanColor": "0.16470588 0.65882353 0.53725490",
    "ANSIWhiteColor": "0.60000000 0.81960784 0.80784314",
    "ANSIBrightBlackColor": "0.03921569 0.21568627 0.28627451",
    "ANSIBrightRedColor": "0.76078431 0.19215686 0.15294118",
    "ANSIBrightGreenColor": "0.20000000 0.52156863 0.61960784",
    "ANSIBrightYellowColor": "0.92941176 0.70588235 0.26274510",
    "ANSIBrightBlueColor": "0.09803922 0.32941176 0.40000000",
    "ANSIBrightMagentaColor": "0.53333333 0.54901961 0.65098039",
    "ANSIBrightCyanColor": "0.16470588 0.65882353 0.53725490",
    "ANSIBrightWhiteColor": "0.82745098 0.92156863 0.91372549",
    "BackgroundColor": "0.04705882 0.06274510 0.07843137",
    "TextColor": "0.34901961 0.61176471 0.67058824",
    "TextBoldColor": "0.34901961 0.61176471 0.67058824",
    "CursorColor": "0.34901961 0.61176471 0.67058824",
    "SelectionColor": "0.03529412 0.12156863 0.18039216"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gotham"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gotham.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
