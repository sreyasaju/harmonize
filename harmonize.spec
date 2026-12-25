# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_data_files, collect_all

block_cipher = None

# --- audio libs ---
# Ditched collect_all("PySide6") up here. It was grabbing all the parent folders
librosa_datas = collect_data_files("librosa")
numba_datas = collect_data_files("numba")
scipy_datas = collect_data_files("scipy")

sd_datas, sd_binaries, sd_hidden = collect_all("sounddevice")

a = Analysis(
    ["main.py"],
    pathex=["."],
    binaries=[], # removed pyside6_binaries variable from here
    datas=librosa_datas + numba_datas + scipy_datas + [ 
        ("assets", "assets"),
        ("ui", "ui"),
        ("lily.wav", "."),
        ("sample_pitches.txt", "."),
        ("res_rc.py", "."),
    ],
    hiddenimports=[ 
        "PySide6.QtCore",
        "PySide6.QtGui",
        "PySide6.QtWidgets",
        "PySide6.QtMultimedia",
        "pyaudio",
        "sounddevice",
        "soundfile",
        "mido",
        "numpy",
        "scipy",
        "librosa",
        "numba",
        "numba.core",
        "numba.core.types",
        "numba.core.typing",
        "numba.core.dispatcher",
        "numba.np",
        "numba.np.numpy_support",
        "llvmlite",
        "llvmlite.binding",
        "sklearn",
        "joblib",
        "cffi",
        "pydub",
        "matplotlib",
        "matplotlib.backends.backend_qtagg",
    ],
    excludes=[
        "PyQt5",
        "PyQt6",
        "tkinter",
        "_tkinter",
        "PySide6.QtWebEngine",
        "PySide6.QtWebEngineCore",
        "PySide6.QtWebEngineWidgets",
        "PySide6.QtWebEngineQuick",
        "PySide6.QtNetwork", 
    ],
    runtime_hooks=["rthooks/qt_patch.py"],
    noarchive=False,
    optimize=0,
)


# removeqtWebEngine data completely
a.binaries = [b for b in a.binaries if "QtWebEngine" not in b[0] and "QtWebEngine" not in b[1]]
a.datas = [d for d in a.datas if "QtWebEngine" not in d[0] and "QtWebEngine" not in d[1]]

pyz = PYZ(a.pure, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="harmonize",
    debug=False,
    console=False,
    upx=False
)

app = BUNDLE(
    exe,
    name="harmonize.app",
    bundle_identifier="com.sreyasaju.harmonize",
    info_plist={
        "NSMicrophoneUsageDescription": "Harmonize records your voice to convert it to MIDI.",
    },
)