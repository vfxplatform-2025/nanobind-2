# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory: {build_path}")
        for item in os.listdir(build_path):
            item_path = os.path.join(build_path, item)
            if os.path.isdir(item_path):
                shutil.rmtree(item_path)
            else:
                os.remove(item_path)

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path)

def ensure_source(version, source_path):
    src_dir = os.path.join(source_path, "source", f"nanobind-{version}")
    if not os.path.exists(src_dir):
        print(f"🔁 Source missing. You may need to run get_source.sh...")
    else:
        print(f"✅ Source present: {src_dir}")
        
        # Check robin-map headers are present
        robin_map_dir = os.path.join(src_dir, "ext", "robin_map", "tsl")
        if not os.path.exists(robin_map_dir):
            print(f"⚠️  robin-map headers missing. Please run get_source.sh to download dependencies.")
        else:
            print(f"✅ robin-map headers present: {robin_map_dir}")

def copy_package_py(source_path, install_path):
    src_pkg = os.path.join(source_path, "package.py")
    dst_pkg = os.path.join(install_path, "package.py")
    if os.path.exists(src_pkg):
        print(f"📄 Copying package.py → {dst_pkg}")
        shutil.copy(src_pkg, dst_pkg)

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "2.5.0")
    src_dir = os.path.join(source_path, "source", f"nanobind-{version}")

    clean_build_dir(build_path)

    if "install" in targets:
        install_path = f"/core/Linux/APPZ/packages/nanobind/{version}"
        clean_install_dir(install_path)

    ensure_source(version, source_path)

    os.makedirs(build_path, exist_ok=True)

    cmake_args = [
        f"-DCMAKE_INSTALL_PREFIX={install_path}",
        "-DCMAKE_BUILD_TYPE=Release",
        "-DNB_USE_SUBMODULE_DEPS=OFF",
        "-DNB_TEST=OFF",
        "-DNB_CREATE_INSTALL_RULES=ON"
    ]

    run_cmd(f"cmake {' '.join(cmake_args)} {src_dir}", cwd=build_path)
    run_cmd("cmake --build . --config Release -j$(nproc)", cwd=build_path)

    if "install" in targets:
        run_cmd("cmake --install .", cwd=build_path)
        copy_package_py(source_path, install_path)

    # Create build marker
    build_marker = os.path.join(build_path, "build.rxt")
    with open(build_marker, 'w') as f:
        f.write("nanobind build completed\n")

    print("✅ nanobind build completed.")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        install_path=os.environ["REZ_BUILD_INSTALL_PATH"],
        targets=sys.argv[1:]
    )

