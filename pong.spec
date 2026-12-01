# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

root = Path(SPECPATH)
a = Analysis(
    [str(root / "pong.py")],
    pathex=[str(root)],
    binaries=[],
    datas=[(str(root / "image"), "image"), (str(root / "music"), "music")],
    hiddenimports=[],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, a.binaries, a.datas, [],
    name="pong",
    console=False,
    icon=str(root / "image" / "ping_pong.ico"),
)
