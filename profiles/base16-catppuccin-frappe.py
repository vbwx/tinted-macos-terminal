#!/usr/bin/python3
# Catppuccin Frappe for macOS Terminal
# License: MIT
# Scheme author: https://github.com/catppuccin/catppuccin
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
    "ANSIBlackColor": "0.16078431 0.17254902 0.23529412",
    "ANSIRedColor": "0.90588235 0.50980392 0.51764706",
    "ANSIGreenColor": "0.65098039 0.81960784 0.53725490",
    "ANSIYellowColor": "0.89803922 0.78431373 0.56470588",
    "ANSIBlueColor": "0.54901961 0.66666667 0.93333333",
    "ANSIMagentaColor": "0.79215686 0.61960784 0.90196078",
    "ANSICyanColor": "0.50588235 0.78431373 0.74509804",
    "ANSIWhiteColor": "0.94901961 0.83529412 0.81176471",
    "ANSIBrightBlackColor": "0.31764706 0.34117647 0.42745098",
    "ANSIBrightRedColor": "0.90588235 0.50980392 0.51764706",
    "ANSIBrightGreenColor": "0.65098039 0.81960784 0.53725490",
    "ANSIBrightYellowColor": "0.89803922 0.78431373 0.56470588",
    "ANSIBrightBlueColor": "0.54901961 0.66666667 0.93333333",
    "ANSIBrightMagentaColor": "0.79215686 0.61960784 0.90196078",
    "ANSIBrightCyanColor": "0.50588235 0.78431373 0.74509804",
    "ANSIBrightWhiteColor": "0.72941176 0.73333333 0.94509804",
    "BackgroundColor": "0.18823529 0.20392157 0.27450980",
    "TextColor": "0.77647059 0.81568627 0.96078431",
    "TextBoldColor": "0.77647059 0.81568627 0.96078431",
    "CursorColor": "0.77647059 0.81568627 0.96078431",
    "SelectionColor": "0.25490196 0.27058824 0.34901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Catppuccin Frappe"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Catppuccin Frappe.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
