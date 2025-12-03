# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for Cerberus

block_cipher = None

a = Analysis(
    ['cerberus/main.py'],
    pathex=[],
    binaries=[],
    datas=[
        # Include the compiled C++ extension module
        ('build/_cerberus*.so', 'cerberus'),
    ],
    hiddenimports=[
        'colorama',
        'cerberus',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='cerberus',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
