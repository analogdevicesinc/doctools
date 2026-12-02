#!/bin/bash

set -e

zypper install -y --no-recommends \
    go

GIT_LFS_VERSION=$1
GIT_LFS_SHA=$2

curl -f -o git-lfs.tar.gz -L https://github.com/git-lfs/git-lfs/archive/${GIT_LFS_VERSION}.tar.gz
sha256sum git-lfs.tar.gz
echo "$GIT_LFS_SHA git-lfs.tar.gz" | sha256sum -c

tar xzf git-lfs.tar.gz

GIT_LFS_DIR=$(tar tzf git-lfs.tar.gz | head -1)
cd "$GIT_LFS_DIR"

make

install -m 755 bin/git-lfs /usr/local/bin/git-lfs

cd ..
rm -r "$GIT_LFS_DIR" git-lfs.tar.gz

zypper remove -yu go

git lfs install --system
