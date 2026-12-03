#!/bin/bash
# One-time setup on a rented Linux GPU pod (Ubuntu + NVIDIA driver): Blender 5.2.2 from an official mirror (checksum
# verified), its runtime libraries, Pillow for the titles.  Run from /workspace:  bash openhouse-3d/houses/bryce/cloud/setup_pod.sh
set -euo pipefail
cd /workspace
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq xz-utils libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 libxxf86vm1 \
  libxfixes3 libx11-6 libglu1-mesa > /dev/null
if [ ! -x blender/blender ]; then
  curl -fsSL -o blender.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.2-linux-x64.tar.xz
  echo "84098912789dc450e95697c4184fb8a90acbe5111c2ba4aede3fecb57806a168  blender.tar.xz" | sha256sum -c -
  mkdir -p blender && tar -xJf blender.tar.xz -C blender --strip-components=1 && rm blender.tar.xz
fi
python3 -m pip install -q pillow numpy imageio-ffmpeg
nvidia-smi --query-gpu=index,name,memory.total,driver_version --format=csv
./blender/blender --version | head -1
./blender/blender -b --python-expr "import bpy; p = bpy.context.preferences.addons['cycles'].preferences; \
p.compute_device_type = 'OPTIX'; p.refresh_devices(); print('OPTIX devices:', [d.name for d in p.devices if d.type == 'OPTIX'])" 2>&1 | grep OPTIX
