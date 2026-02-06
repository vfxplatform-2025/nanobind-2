# nanobind 2.5.0 빌드 계획

## 🎯 프로젝트 개요
- **목표**: nanobind 2.5.0 패키지를 Rez 시스템으로 빌드
- **위치**: `/home/m83/chulho/nanobind/2.5.0`
- **빌드 시스템**: Rez 패키지 관리 시스템 사용

## 📁 현재 파일 구조
```
/home/m83/chulho/nanobind/2.5.0/
├── package.py          # Rez 패키지 정의 (Python 3.9+, cmake, ninja 의존성)
├── rezbuild.py         # 빌드 스크립트 (⚠️ 현재 zlib용으로 설정됨)
├── get_source.sh       # 소스 다운로드 스크립트 (✅ 정상)
├── CLAUDE.md          # 빌드 가이드 문서 (✅ 생성 완료)
├── nano.log           # 빌드 로그 파일 (현재 비어있음)
├── .claude/
│   └── plan.md        # 이 계획 문서
└── source/
    └── nanobind-2.5.0/ # 소스 코드 (✅ 다운로드 완료)
```

## 🔍 분석된 문제점

### 1. rezbuild.py 수정 필요
현재 `rezbuild.py`는 zlib 빌드용으로 작성되어 있어 다음과 같은 수정이 필요합니다:

| 현재 (zlib용) | 수정 필요 (nanobind용) |
|--------------|----------------------|
| `version = "1.2.13"` | `version = "2.5.0"` |
| `src_dir = source/zlib-{version}` | `src_dir = source/nanobind-{version}` |
| `configure --prefix=...` | CMake 사용 |
| `make -j$(nproc)` | `ninja` 또는 `make` |
| `make check` | `ctest` |
| zlib 헤더 복사 로직 | nanobind 설치 구조에 맞게 수정 |

### 2. 빌드 시스템 차이
- **zlib**: autotools 기반 (configure/make)
- **nanobind**: CMake/Ninja 기반

## 📝 수정 계획

### rezbuild.py 수정 내용

```python
def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "2.5.0")
    src_dir = os.path.join(source_path, "source", f"nanobind-{version}")
    
    # CMake 빌드 설정
    cmake_args = [
        f"-DCMAKE_INSTALL_PREFIX={install_root}",
        "-DCMAKE_BUILD_TYPE=Release",
        "-DPython_EXECUTABLE=/usr/bin/python3.9",
        "-DNB_CREATE_INSTALL_RULES=ON",
        "-DNB_TEST=OFF",  # 테스트는 별도로 실행
        "-GNinja"  # Ninja 생성기 사용
    ]
    
    # 빌드 디렉토리에서 CMake 실행
    run_cmd(f"cmake {src_dir} {' '.join(cmake_args)}")
    run_cmd("ninja")
    
    if "install" in targets:
        run_cmd("ninja install")
        # nanobind 특화 설치 후처리
```

## 🚀 실행 순서

1. **현재 빌드 시도** (사용자가 진행)
   ```bash
   rez-build --install
   ```

2. **에러 로그 분석**
   - `/home/m83/chulho/nanobind/2.5.0/nano.log` 확인
   - 에러 원인 파악

3. **스크립트 수정**
   - rezbuild.py를 nanobind용으로 수정
   - 필요시 package.py 업데이트

4. **재빌드 시도**
   - 수정된 스크립트로 빌드 재실행
   - 성공할 때까지 반복

## ⏳ 현재 상태
- **대기 중**: 사용자의 빌드 시도 및 에러 로그 기록
- **준비됨**: 로그 분석 및 스크립트 수정

## 📌 참고사항
- Python 3.9 사용 가능 확인 (`/usr/bin/python3.9`)
- nanobind는 robin_map 서브모듈 필요 (자동 다운로드 또는 별도 처리 필요)
- 설치 경로: `/core/Linux/APPZ/packages/nanobind/2.5.0`