"""Empaqueta el portal como aplicación: ZIP portable, APK de Android y ejecutable de escritorio.

Uso: uv run --group site --group apps python tools/build_apps.py [portable android escritorio]
Los nombres no llevan versión para que los enlaces a la última release no cambien.
Cada artefacto queda en dist/ y se comprueba que traiga todas las clases antes de darlo por bueno.
"""
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

import build_site
from build import ROOT, curriculum

DIST = ROOT / "dist"
ANDROID = ROOT / "apps" / "android"
NAME = "reclutamiento"
CLASS_PAGE = re.compile(r"01-learning-path/B\d\d/B\d\d-C\d\d\.html$")
README = """Professional Recruitment Learning Path {version}

Todo el programa para usar sin conexion: abre index.html con tu navegador.
Material formativo, sin revision experta. Contenido CC BY-NC-SA 4.0.
"""


def version():
    return re.search(r'(?m)^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8")).group(1)


def app_site(work):
    """El portal sin las imágenes remotas (insignias), que sin conexión quedarían rotas."""
    build_site.main()
    target = work / "site"
    shutil.copytree(build_site.SITE, target)
    for page in target.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        clean = re.sub(r'<img[^>]+src="https?://[^"]*"[^>]*>', "", text)
        if clean != text:
            page.write_text(clean, encoding="utf-8", newline="\n")
    return target


def verify(archive):
    """Abre el archivo y cuenta las clases que lleva dentro."""
    if archive.suffix in (".zip", ".apk"):
        with zipfile.ZipFile(archive) as z:
            names = z.namelist()
    else:
        with tarfile.open(archive) as t:
            names = t.getnames()
    found = sum(bool(CLASS_PAGE.search(n.replace("\\", "/"))) for n in names)
    expected = len(curriculum()[0])
    if found != expected:
        sys.exit(f"{archive.name}: trae {found} clases y deberían ser {expected}")
    print(f"{archive.name}: {found} clases · {archive.stat().st_size / 1e6:.1f} MB")


def portable(site, work):
    target = DIST / f"{NAME}-portable.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("LEEME.txt", README.format(version=version()))
        for path in sorted(site.rglob("*")):
            if path.is_file():
                z.write(path, path.relative_to(site).as_posix())
    verify(target)


def sdk_tool(name):
    """La herramienta de las build-tools más recientes del SDK de Android."""
    sdk = Path(os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT")
               or Path(os.environ.get("LOCALAPPDATA", "")) / "Android" / "Sdk")
    versions = sorted((sdk / "build-tools").glob("*"), key=lambda p: [int(n) for n in re.findall(r"\d+", p.name)])
    if not versions:
        sys.exit("No se encontró el SDK de Android; define ANDROID_HOME.")
    suffix = {"aapt2": ".exe", "zipalign": ".exe", "d8": ".bat", "apksigner": ".bat"}[name] if os.name == "nt" else ""
    platforms = sorted((sdk / "platforms").glob("android-*"),
                       key=lambda p: [int(n) for n in re.findall(r"\d+", p.name)])
    return str(versions[-1] / (name + suffix)), str(platforms[-1] / "android.jar")


def keytool():
    """keytool no siempre está en el PATH: se busca junto a la instalación de Java en uso."""
    properties = subprocess.run(["java", "-XshowSettings:properties", "-version"],
                                capture_output=True, text=True, check=True).stderr
    home = Path(re.search(r"java\.home = (.+)", properties).group(1).strip())
    return home / "bin" / ("keytool.exe" if os.name == "nt" else "keytool")


def android(site, work):
    """APK sin Gradle: recursos con aapt2, código con javac y d8, y firma de prueba."""
    run = lambda *args: subprocess.run([str(a) for a in args], check=True)
    aapt2, jar = sdk_tool("aapt2")
    assets = work / "assets"
    shutil.copytree(site, assets / "site")
    number = [int(n) for n in version().split(".")]
    code = number[0] * 10000 + number[1] * 100 + number[2]
    run(aapt2, "compile", "--dir", ANDROID / "res", "-o", work / "res.zip")
    run(aapt2, "link", "-o", work / "base.apk", "-I", jar, "--manifest", ANDROID / "AndroidManifest.xml",
        "-A", assets, "--min-sdk-version", "24", "--target-sdk-version", "34",
        "--version-code", str(code), "--version-name", version(), work / "res.zip")
    classes = work / "classes"
    run("javac", "--release", "11", "-encoding", "UTF-8", "-classpath", jar, "-d", classes,
        ANDROID / "MainActivity.java")
    run(sdk_tool("d8")[0], "--min-api", "24", "--lib", jar, "--output", work, *classes.rglob("*.class"))
    with zipfile.ZipFile(work / "base.apk", "a", zipfile.ZIP_DEFLATED) as z:
        z.write(work / "classes.dex", "classes.dex")
    run(sdk_tool("zipalign")[0], "-f", "4", work / "base.apk", work / "aligned.apk")
    # Firma de prueba, generada en cada compilación: sirve para instalar, no para publicar en una tienda.
    keystore = work / "debug.keystore"
    run(keytool(), "-genkeypair", "-keystore", keystore, "-storepass", "android", "-keypass", "android",
        "-alias", "androiddebugkey", "-keyalg", "RSA", "-keysize", "2048", "-validity", "10000",
        "-dname", "CN=Android Debug,O=Android,C=US")
    target = DIST / f"{NAME}-android.apk"
    run(sdk_tool("apksigner")[0], "sign", "--ks", keystore, "--ks-pass", "pass:android",
        "--v4-signing-enabled", "false", "--out", target, work / "aligned.apk")
    run(sdk_tool("apksigner")[0], "verify", target)
    verify(target)


def desktop(site, work):
    """Ejecutable del sistema en que se corre (PyInstaller no compila para otros)."""
    system = {"Windows": "windows", "Linux": "linux", "Darwin": "macos"}[platform.system()]
    machine = "arm64" if platform.machine().lower() in ("arm64", "aarch64") else "x64"
    subprocess.run([sys.executable, "-m", "PyInstaller", "--onefile", "--noconfirm", "--name", NAME,
                    "--add-data", f"{site}{os.pathsep}site", "--distpath", str(work / "bin"),
                    "--workpath", str(work / "build"), "--specpath", str(work),
                    str(ROOT / "apps" / "escritorio.py")], check=True)
    binary = work / "bin" / (NAME + (".exe" if system == "windows" else ""))
    # La prueba que vale es ejecutar el binario y que cuente lo que lleva dentro.
    subprocess.run([str(binary), "--check"], check=True, timeout=300)
    base = f"{NAME}-{system}-{machine}"
    if system == "windows":
        shutil.copyfile(binary, DIST / f"{base}.exe")
        print(f"{base}.exe: {(DIST / f'{base}.exe').stat().st_size / 1e6:.1f} MB")
        return
    with tarfile.open(DIST / f"{base}.tar.gz", "w:gz") as t:
        t.add(binary, NAME)
    print(f"{base}.tar.gz: {(DIST / f'{base}.tar.gz').stat().st_size / 1e6:.1f} MB")


def main():
    targets = {"portable": portable, "android": android, "escritorio": desktop}
    wanted = sys.argv[1:] or list(targets)
    DIST.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        site = app_site(Path(tmp))
        for name in wanted:
            work = Path(tmp) / name
            work.mkdir()
            targets[name](site, work)


if __name__ == "__main__":
    main()
