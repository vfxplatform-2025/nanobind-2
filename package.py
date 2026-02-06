# -*- coding: utf-8 -*-
name = "nanobind"
version = "2.5.0"

authors = ["m83"]
description = "nanobind 2.5.0 for VFX platform"

build_requires = ["cmake", "ninja", "python-3.13"]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.NANOBIND_ROOT = "{root}"
    env.PYTHONPATH.append("{root}")  # nanobind Python 모듈이 {root}/nanobind에 있음
    env.CMAKE_PREFIX_PATH.prepend("{root}/nanobind/cmake")  # CMake 설정 파일 경로
    env.CPLUS_INCLUDE_PATH.prepend("{root}/nanobind/include")  # 헤더 파일 경로

