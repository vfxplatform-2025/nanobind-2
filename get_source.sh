#!/bin/bash
set -e

VERSION="2.5.0"
PKG_NAME="nanobind"
SRC_DIR="$(pwd)/source"
ARCHIVE_NAME="v${VERSION}.tar.gz"
DOWNLOAD_URL="https://github.com/wjakob/nanobind/archive/refs/tags/${ARCHIVE_NAME}"
DEST_DIR="${SRC_DIR}/${PKG_NAME}-${VERSION}"

echo "📦 Downloading ${PKG_NAME} ${VERSION} from GitHub..."
mkdir -p "${SRC_DIR}"
cd "${SRC_DIR}"

if [ -d "${DEST_DIR}" ]; then
    echo "✅ Source directory already exists: ${DEST_DIR}"
    exit 0
fi

curl -L -o "${ARCHIVE_NAME}" "${DOWNLOAD_URL}"
tar -xf "${ARCHIVE_NAME}"
mv "${PKG_NAME}-${VERSION}" "${PKG_NAME}-${VERSION}"
rm -f "${ARCHIVE_NAME}"

echo "✅ Downloaded and extracted to: ${DEST_DIR}"

# Download and install robin-map dependency
ROBIN_VERSION="1.3.0"
ROBIN_ARCHIVE="robin-map-${ROBIN_VERSION}.tar.gz"
ROBIN_URL="https://github.com/Tessil/robin-map/archive/refs/tags/v${ROBIN_VERSION}.tar.gz"
ROBIN_DEST="${DEST_DIR}/ext/robin_map"

echo "📦 Downloading robin-map ${ROBIN_VERSION}..."
if [ ! -f "${ROBIN_ARCHIVE}" ]; then
    curl -L -o "${ROBIN_ARCHIVE}" "${ROBIN_URL}"
fi

if [ ! -d "robin-map-${ROBIN_VERSION}" ]; then
    tar -xf "${ROBIN_ARCHIVE}"
fi

echo "📂 Installing robin-map headers..."
mkdir -p "${ROBIN_DEST}"
cp -r "robin-map-${ROBIN_VERSION}/include/tsl" "${ROBIN_DEST}/"

echo "✅ robin-map headers installed to: ${ROBIN_DEST}/tsl"

