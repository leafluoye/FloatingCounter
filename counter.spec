# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

wv_datas, wv_binaries, wv_hidden = collect_all('webview')
clr_datas, clr_binaries, clr_hidden = collect_all('clr_loader')
pn_datas, pn_binaries, pn_hidden = collect_all('pythonnet')

a = Analysis(
    ['counter.py'],
    pathex=[],
    binaries=wv_binaries + clr_binaries + pn_binaries,
    datas=[
        ('assets/app_icon.ico', 'assets'),
        ('counter_app/settings_assets', 'counter_app/settings_assets'),
    ] + wv_datas + clr_datas + pn_datas,
    hiddenimports=wv_hidden + clr_hidden + pn_hidden + [
        'webview.platforms.winforms',
        'webview.platforms.edgechromium',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='counter',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['assets/app_icon.ico'],
)
