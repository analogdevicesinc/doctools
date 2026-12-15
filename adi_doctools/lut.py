from __future__ import annotations

from typing import Literal, TypedDict


class Banner(TypedDict):
    msg: str | None  # None to disable banner
    a_href: str
    a_text: str


class Modules(TypedDict):
    javascript: list[str] | None
    stylesheet: list[str] | None


class Repo(TypedDict):
    alt: str | None
    pathname: str
    name: str
    longname: str | None
    description: str
    category: str
    branch: str
    visibility: str
    topic: dict[str, str] | None
    extra: tuple[str, list[str], bool] | None
    parent: str | None
    proprietary: bool | None
    builder: Literal['html', 'dirhtml']


class LUT(TypedDict):
    remote_ssh: str
    remote_https: str
    remote_doc: str
    remote_alt: str
    source_hostname: str
    source_hostname_raw: str
    repos: dict[str, Repo]
    banner: Banner
    modules: Modules


remote_ssh = "git@github.com:analogdevicesinc/{}.git"
remote_https = "https://github.com/analogdevicesinc/{}.git"
remote_doc = "https://analogdevicesinc.github.io/"
remote_alt = "https://developer.analog.com/docs/"
source_hostname = "https://github.com/analogdevicesinc/{repository}/tree/{branch}/{pathname}"
source_hostname_raw = "https://raw.githubusercontent.com/analogdevicesinc/{repository}/refs/heads/{branch}/{pathname}"
source_internal_org = "adi-innersource"

repos = {
    'analogdevicesinc.github.io': Repo(
        alt='os-tools',
        pathname='docs',
        name='Landing Page',
        description='',
        category='system',
        branch='main',
        visibility='hidden'
    ),
    'system-level': Repo(
        pathname='docs',
        name='System Level',
        description='User guides and tutorials for evaluation boards, software and hardware.',
        category='system',
        branch='main',
        visibility='public'
    ),
    'hdl': Repo(
        pathname='docs',
        extra=(
            # cwd      # cmd            # no_parallel
            "library", ["make", "all"], False
        ),
        name='HDL',
        description='HDL libraries and projects for reference designs and prototyping systems.',
        category='hdl',
        branch='main',
        visibility='public'
    ),
    'testbenches': Repo(
        pathname='docs',
        name='HDL Testbenches',
        description='HDL testbenches for reference designs and prototyping systems.',
        category='hdl',
        branch='main',
        visibility='public',
        parent='hdl'
    ),
    'hw-test': Repo(
        pathname='docs',
        name='Hardware Tests',
        description='Run hardware tests based on events, with changed-files test selection.',
        category='tool',
        branch='main',
        visibility='public'
    ),
    'linux': Repo(
        pathname='docs',
        name='Linux',
        description='Reduced Linux kernel for staging or non-upstream drivers.',
        category='driver',
        branch='ci',
        visibility='public'
    ),
    'linux-security-vulns': Repo(
        builder='html',
        pathname='docs',
        name='Linux Security Vulns',
        description='Vulnerabilities monitoring workflow for the Linux kernel.',
        category='system',
        branch='ci',
        visibility='public'
    ),
    'lnxdsp-adi-meta': Repo(
        alt='meta-adi',
        pathname='docs',
        name='Yocto',
        description='Yocto layers for ADI devices, including Digital Signal Processors (ADSP).',
        category='system',
        branch='main',
        visibility='public'
    ),
    'br2-external': Repo(
        pathname='docs',
        name='br2-external',
        description='Buildroot configuration that cannot be mainlined, covers ADSP and Xilinx targets.',
        category='system',
        branch='main',
        visibility='public'
    ),
    'kuiper': Repo(
        alt='adi-kuiper',
        pathname='docs',
        name='Kuiper',
        description='A Debian-based Linux distribution designed for our hardware and evaluation boards.',
        category='system',
        branch='main',
        visibility='public'
    ),
    'pyadi-iio': Repo(
        builder='html',
        pathname='doc/source',
        name='pyadi-iio',
        longname='Python interfaces for hardware with Industrial I/O drivers',
        description='Python abstraction layer for  IIO drivers.',
        category='library',
        branch='main',
        visibility='public'
    ),
    'pyadi-dt': Repo(
        pathname='doc/source',
        name='pyadi-dt',
        longname='Device tree management tools for hardware',
        description='Library and CLI for managing device trees components.',
        category='library',
        branch='main',
        visibility='public'
    ),
    'pyadi-jif': Repo(
        pathname='doc/source',
        name='pyadi-jif',
        longname='Python Configurator for ADI JESD204 Interface Framework (JIF)',
        description='Python interface for the ADI JESD Interface Framework.',
        category='tool',
        branch='main',
        visibility='public'
    ),
    'genalyzer': Repo(
        pathname='doc',
        name='Genalyzer',
        description='A C++ library that facilitates common used data-converter RF performance metrics.',
        category='tool',
        branch='main',
        visibility='public'
    ),
    'libiio': Repo(
        pathname='doc/source',
        name='libiio',
        description='Cross-platform library to access IIO devices.',
        category='library',
        branch='main',
        visibility='public'
    ),
    'no-OS': Repo(
        alt='no-os',
        pathname='doc/sphinx/source',
        name='no-OS',
        description='Bare-metal software framework for drivers and applications.',
        category='driver',
        branch='main',
        visibility='public'
    ),
    'precision-converters-firmware': Repo(
        builder='html',
        pathname='doc/sphinx',
        name='Precision Converters Firmware',
        description='Embedded firmware applications for precision converters on SDP-K1 and others.',
        category='system',
        branch='main',
        visibility='public'
    ),
    'PrecisionToolbox': Repo(
        alt='precision-toolbox',
        pathname='docs/source',
        name='Precision Toolbox',
        description='Set of tools to interface precision converters within MATLAB and Simulink.',
        category='library',
        branch='main',
        visibility='public'
    ),
    'adi_ros2': Repo(
        alt='adi-ros2',
        builder='html',
        pathname='src/adi_ros2/doc',
        name='ROS2',
        description='Robotics SDK with ROS 2 packages and tools in pre-configured container images.',
        category='sdk',
        branch='humble',
        visibility='public'
    ),
    'ad-r1m-ros2': Repo(
        builder='html',
        pathname='ad_r1m/doc',
        name='AD-R1M ROS2',
        description='Open Mobile Robot Platform using ROS 2.',
        category='sdk',
        branch='main',
        visibility='public'
    ),
    'scopy': Repo(
        pathname='docs',
        name='Scopy',
        description='Multi-functional software toolset with strong capabilities for signal analysis.',
        category='tool',
        branch='main',
        visibility='public'
    ),
    'analog-attach': Repo(
        builder='html',
        pathname='docs',
        name='Analog Attach',
        description='VS Code extension for configuring Device Tree files and overlays.',
        category='tool',
        branch='main',
        visibility='public'
    ),
    'datax-rt-framework': Repo(
        builder='html',
        pathname='doc',
        name='DataX-RT Framework',
        description='Real-time signal-processing framework for compute platforms.',
        category='sdk',
        branch='main',
        visibility='public'
    ),
    'edgebench': Repo(
        pathname='',
        name='EdgeBench',
        description='Benchmarking framework for evaluating performance on edge computing platforms.',
        category='tool',
        branch='',
        visibility='public',
        proprietary=True
    ),
    'evaluation-studio': Repo(
        pathname='',
        name='Evaluation Studio',
        description='Desktop application for evaluating products, with plug-in hardware support, register control, data capture, and analysis.',
        category='tool',
        branch='',
        visibility='public',
        proprietary=True
    ),
    'codefusion-studio': Repo(
        pathname='',
        name='CodeFusion Studio',
        description='Integrated development environment for embedded software development on ADI platforms.',
        category='tool',
        branch='',
        visibility='public',
        proprietary=True
    ),
    'HighSpeedConverterToolbox': Repo(
        pathname='CI/gen_doc/docs',
        name='High Speed Converter Toolbox',
        description='MATLAB toolbox for ADI high speed converter products.',
        category='tool',
        branch='master',
        visibility='hidden'
    ),
    'RFMicrowaveToolbox': Repo(
        pathname='CI/gen_doc/source',
        name='RF Microwave Toolbox',
        description='MATLAB toolbox for ADI RF and microwave models and control interfaces.',
        category='tool',
        branch='main',
        visibility='hidden'
    ),
    'ToF': Repo(
        pathname='',
        name='ToF',
        description='Repository for the ADTF3175D evaluation kit.',
        category='system',
        branch='main',
        visibility='hidden'
    ),
    'TransceiverToolbox': Repo(
        pathname='CI/doc/source',
        name='Transceiver Toolbox',
        description='MATLAB toolbox for ADI transceiver products.',
        category='tool',
        branch='main',
        visibility='hidden'
    ),
    'cim': Repo(
        pathname='',
        name='Code in Motion',
        description='Tool for managing multi-repository projects in reproducible workspaces.',
        category='tool',
        branch='main',
        visibility='hidden'
    ),
    'iio_ros2': Repo(
        pathname='doc',
        name='IIO ROS2',
        description='ROS 2 package for interfacing with IIO devices.',
        category='sdk',
        branch='lyrical',
        visibility='hidden'
    ),
    'imu_ros2': Repo(
        pathname='doc',
        name='IMU ROS2',
        description='ROS 2 driver package for ADI IMU devices with IIO driver support.',
        category='sdk',
        branch='lyrical',
        visibility='hidden'
    ),
    'libadrv9002-iio': Repo(
        pathname='',
        name='libadrv9002-iio',
        description='Profile generation library for ADRV9002/3/4 transceivers.',
        category='library',
        branch='main',
        visibility='hidden'
    ),
    'libm2k': Repo(
        pathname='',
        name='libm2k',
        description='Library for interfacing with the ADALM2000.',
        category='library',
        branch='main',
        visibility='hidden'
    ),
    'msdk': Repo(
        pathname='',
        name='MSDK',
        description='Software development kit for ADI MAX-series microcontrollers.',
        category='sdk',
        branch='main',
        visibility='hidden'
    ),
    'doctools': Repo(
        pathname='docs',
        name='Doctools',
        description='Documentation guidelines, extensions, and tools.',
        category='tool',
        branch='main',
        visibility='public'
    ),
}

banner = Banner(
    msg=None,
    a_href='',
    a_text=''
)

"""
Allows to inject extra scripts and stylesheets on the hosted documentation.
The app.js looks the metadata.json and insert tags to load each module of the array.
All files must be (generated) at the theme static folder, to be copied over the
documentation build.
The advantage of this approach is that regardless of the tools' built doc version,
it will always fetch the latest and greatest.
See also: ci/rollup.config.app.mjs

To provide a slight speed boost, the JavaScript 'bets' that the metadata.json
contains extra.*.*, appending to the page before the metadata loads,
other items will be appended after metadata.json is fetched.
"""
modules = Modules(
    javascript=['extra.umd.js'],
    stylesheet=['extra.min.css']
)


def open_repos() -> dict[str, Repo]:
    """Repositories with sources and docs hosted on GitHub."""
    return {k: v for k, v in repos.items() if not v.get('proprietary')}


def get_lut():
    # TODO dynamic lut fetch
    return LUT(remote_ssh=remote_ssh,
               remote_https=remote_https,
               remote_doc=remote_doc,
               remote_alt=remote_alt,
               source_hostname=source_hostname,
               source_hostname_raw=source_hostname_raw,
               repos=repos,
               banner=banner,
               modules=modules)
