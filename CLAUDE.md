# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 패키지 개요

nanobind 2.5.0을 위한 Rez 패키지입니다. nanobind는 경량 C++/Python 바인딩 라이브러리로, VFX 플랫폼 환경에서 빌드하고 설치하기 위해 Rez 통합 커스텀 빌드 시스템을 사용합니다.

## 빌드 시스템 구조

### 주요 파일
- `package.py`: Rez 패키지 정의 (의존성: cmake, ninja, python-3.9+)
- `rezbuild.py`: nanobind용 Rez 통합 커스텀 빌드 스크립트
- `get_source.sh`: GitHub에서 nanobind 및 tsl_robin_map 소스 다운로드
- `source/nanobind-2.5.0/`: 압축 해제된 nanobind 소스 코드
- `source/robin-map-1.3.0/`: tsl_robin_map 헤더 파일들

### 빌드 명령어

```bash
# 소스가 없으면 다운로드 (nanobind + tsl_robin_map 포함)
bash get_source.sh

# Rez로 빌드
rez-build --install

# 또는 CMake로 수동 빌드
cd source/nanobind-2.5.0
mkdir build && cd build
cmake .. -DCMAKE_INSTALL_PREFIX=/core/Linux/APPZ/packages/nanobind/2.5.0 \
         -GNinja \
         -DCMAKE_BUILD_TYPE=Release \
         -DPython_EXECUTABLE=$(which python3.9)
ninja
ninja install
```

**중요**: `get_source.sh`는 nanobind 소스와 함께 필수 의존성인 tsl_robin_map v1.3.0 헤더 파일들을 자동으로 다운로드하고 `source/nanobind-2.5.0/ext/robin_map/tsl/`에 설치합니다.

## 중요한 빌드 고려사항

1. **Python 버전**: Python 3.9+ 용으로 구성됨. Python 개발 헤더가 필요함.

2. **CMake 요구사항**: nanobind는 CMake 3.15 이상과 적절한 Python 감지 지원이 필요함.

3. **빌드 타입**: 디버깅이 아닌 경우 항상 Release 모드 사용하여 최적 성능 확보.

4. **설치 경로**: 표준 설치 경로는 `/core/Linux/APPZ/packages/nanobind/2.5.0`

5. **tsl_robin_map 의존성**: nanobind는 tsl_robin_map v1.3.0 헤더 파일이 필요합니다. `get_source.sh` 스크립트가 자동으로 처리하므로 별도 설치 불필요.

## 테스트

nanobind는 광범위한 테스트 스위트 포함:

```bash
# 빌드 후 테스트 실행
cd build
ctest --output-on-failure
```

## 일반적인 문제와 해결방법

1. **tsl_robin_map 헤더 누락**: nanobind 빌드 시 robin-map 헤더가 없다는 오류가 발생하는 경우:
   ```bash
   # get_source.sh를 다시 실행하여 의존성 다운로드
   bash get_source.sh
   ```

2. **Python 감지 문제**: Python 실행 파일을 명시적으로 지정:
   ```bash
   cmake .. -DPython_EXECUTABLE=/path/to/python3.9
   ```

3. **빌드 시스템 확인**: `rezbuild.py`가 올바르게 robin-map 헤더 존재를 확인하는지 검증:
   ```bash
   # 헤더 파일 존재 확인
   ls -la source/nanobind-2.5.0/ext/robin_map/tsl/
   ```

## 패키지 상태

- ✅ `rezbuild.py`: nanobind용으로 완전히 구성됨 (CMake/Ninja 빌드)
- ✅ `get_source.sh`: nanobind + tsl_robin_map 자동 다운로드 및 설치
- ✅ tsl_robin_map v1.3.0 헤더 통합 완료