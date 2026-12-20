#!/usr/bin/python3
# Lumina Cherenkov Dark for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.01176471 0.08235294 0.18823529",
    "ANSIRedColor": "0.85882353 0.42352941 0.39215686",
    "ANSIGreenColor": "0.60392157 0.84705882 0.65098039",
    "ANSIYellowColor": "0.91764706 0.82352941 0.57647059",
    "ANSIBlueColor": "0.29803922 0.63137255 1.00000000",
    "ANSIMagentaColor": "0.78039216 0.68235294 0.99607843",
    "ANSICyanColor": "0.56078431 0.90588235 0.99215686",
    "ANSIWhiteColor": "0.63529412 0.70196078 0.79215686",
    "ANSIBrightBlackColor": "0.07843137 0.16078431 0.27450980",
    "ANSIBrightRedColor": "0.90588235 0.56470588 0.53333333",
    "ANSIBrightGreenColor": "0.69803922 0.95294118 0.74901961",
    "ANSIBrightYellowColor": "1.00000000 0.90196078 0.64313725",
    "ANSIBrightBlueColor": "0.56470588 0.73333333 0.93333333",
    "ANSIBrightMagentaColor": "1.00000000 0.80784314 0.98039216",
    "ANSIBrightCyanColor": "0.74901961 0.94901961 1.00000000",
    "ANSIBrightWhiteColor": "0.84313725 0.90588235 0.96078431",
    "BackgroundColor": "0.00784314 0.06666667 0.16078431",
    "TextColor": "0.84313725 0.90588235 0.96078431",
    "TextBoldColor": "0.84313725 0.90588235 0.96078431",
    "CursorColor": "0.84313725 0.90588235 0.96078431",
    "SelectionColor": "0.03921569 0.12156863 0.23137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Cherenkov Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Cherenkov Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
