# PyInstaller ayarlari: HTML arayuzu exe'nin icine gomer.
# Kullanim (Windows'ta): pyinstaller SiberGuvenlikOgren.spec --noconfirm

import os
import shutil

# Arayuz dosyasi ASCII adla paketlenir (farkli Windows dillerinde sorun cikmasin).
os.makedirs('build_web', exist_ok=True)
shutil.copyfile('../SiberGüvenlikÖğren.html', 'build_web/app.html')

block_cipher = None

a = Analysis(
    ['siberguvenlik.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('build_web/app.html', 'web'),
        ('assets/icon.png', 'web'),
    ],
    hiddenimports=['webview.platforms.edgechromium', 'clr_loader'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter', 'unittest'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='SiberGuvenlikOgren',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/icon.ico',
)
