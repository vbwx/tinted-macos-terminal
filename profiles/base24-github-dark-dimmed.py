#!/usr/bin/python3
# Github Dark Dimmed for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.08235294 0.10588235 0.13725490",
    "ANSIRedColor": "0.95686275 0.43921569 0.40392157",
    "ANSIGreenColor": "0.34117647 0.67058824 0.35294118",
    "ANSIYellowColor": "0.77647059 0.56470588 0.14901961",
    "ANSIBlueColor": "0.32549020 0.60784314 0.96078431",
    "ANSIMagentaColor": "0.69019608 0.51372549 0.94117647",
    "ANSICyanColor": "0.22352941 0.77254902 0.81176471",
    "ANSIWhiteColor": "0.94117647 0.96470588 0.98823529",
    "ANSIBrightBlackColor": "0.39607843 0.42352941 0.46274510",
    "ANSIBrightRedColor": "1.00000000 0.57647059 0.54117647",
    "ANSIBrightGreenColor": "0.41960784 0.76862745 0.42745098",
    "ANSIBrightYellowColor": "0.85490196 0.66666667 0.24705882",
    "ANSIBrightBlueColor": "0.42352941 0.71372549 1.00000000",
    "ANSIBrightMagentaColor": "0.86274510 0.74117647 0.98431373",
    "ANSIBrightCyanColor": "0.33725490 0.83137255 0.86666667",
    "ANSIBrightWhiteColor": "0.80392157 0.85098039 0.89803922",
    "BackgroundColor": "0.05098039 0.06666667 0.09019608",
    "TextColor": "0.81960784 0.84313725 0.87843137",
    "TextBoldColor": "0.81960784 0.84313725 0.87843137",
    "CursorColor": "0.81960784 0.84313725 0.87843137",
    "SelectionColor": "0.18431373 0.21568627 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Github Dark Dimmed"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Dark Dimmed.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
