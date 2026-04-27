%global debug_package %{nil}

Name:           qemu-img
Version:        10.1.0
Release:        1%{?dist}
Summary:        QEMU disk image utility
Summary(ru):    Утилита для работы с дисковыми образами QEMU
License:        GPL-2.0-only
URL:            https://www.qemu.org
Source0:        https://download.qemu.org/qemu-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Необходимые зависимости для сборки (минимум для qemu-img).
# EN: Required build dependencies (minimum for qemu-img).
BuildRequires:  glib-devel
BuildRequires:  ninja-build
BuildRequires:  pixman-devel
BuildRequires:  python3-devel

%description
qemu-img is a command-line tool for creating, converting, compressing, and
checking virtual machine disk images (QEMU image formats and more).

%description -l ru
qemu-img — это инструмент для создания, управления, конвертации, сжатия и
проверки дисковых образов виртуальных машин.

%prep
%autosetup -p1 -n qemu-%{version}

%build
# RU: Явно отключаем сборку ivshmem (межпроцессорное разделяемое ОЗУ, нам не нужно).
# EN: Explicitly disable ivshmem build (shared memory device, not needed here).
sed -i 's#ivshmem=yes#ivshmem=no#g' configure

mkdir build
cd build

# RU: Конфигурация сборки:
# RU: отключаем ненужные подсистемы QEMU (эмуляцию, графику, агента и т.д.),
# RU: оставляем только инструменты командной строки (qemu-img, qemu-io и пр.).
# EN: Configure build:
# EN: disable unnecessary QEMU subsystems (emulation, GUI, guest agent, etc.),
# EN: keep only command-line tools (qemu-img, qemu-io, etc.).
sh ../configure \
    --prefix="%{_prefix}" \
    --libdir="%{_libdir}" \
    --datadir="%{_datadir}" \
    --sysconfdir="%{_sysconfdir}" \
    --localstatedir="%{_localstatedir}" \
    --libexecdir="%{_libexecdir}" \
    --disable-system \
    --disable-linux-user \
    --disable-user \
    --disable-gcrypt \
    --disable-glusterfs \
    --disable-xkbcommon \
    --disable-gnutls \
    --disable-gtk \
    --disable-guest-agent \
    --disable-bochs \
    --disable-brlapi \
    --disable-bsd-user \
    --disable-bzip2 \
    --disable-guest-agent-msi \
    --disable-attr \
    --disable-auth-pam \
    --disable-cap-ng \
    --disable-capstone \
    --disable-cloop \
    --disable-curl \
    --disable-curses \
    --disable-debug-info \
    --disable-debug-mutex \
    --disable-lzfse \
    --disable-lzo \
    --disable-membarrier \
    --disable-modules \
    --disable-numa \
    --disable-opengl \
    --disable-debug-tcg \
    --disable-dmg \
    --disable-fdt \
    --disable-hvf \
    --disable-iconv \
    --disable-kvm \
    --disable-cocoa \
    --disable-coroutine-pool \
    --disable-crypto-afalg \
    --disable-libiscsi \
    --disable-libnfs \
    --disable-libpmem \
    --disable-mpath \
    --disable-netmap \
    --disable-sdl-image \
    --disable-seccomp \
    --disable-slirp \
    --disable-virglrenderer \
    --disable-virtfs \
    --disable-vnc \
    --disable-nettle \
    --disable-libssh \
    --disable-libusb \
    --disable-linux-aio \
    --disable-parallels \
    --disable-qcow1 \
    --disable-qed \
    --disable-spice \
    --disable-tcg \
    --disable-vhost-kernel \
    --disable-vhost-net \
    --disable-qom-cast-debug \
    --disable-rbd \
    --disable-rdma \
    --disable-replication \
    --disable-sdl \
    --disable-vte \
    --disable-vvfat \
    --disable-whpx \
    --disable-xen \
    --disable-xen-pci-passthrough \
    --disable-smartcard \
    --disable-snappy \
    --disable-sparse \
    --disable-tpm \
    --disable-usb-redir \
    --disable-vde \
    --disable-vdi \
    --disable-vhost-crypto \
    --disable-vhost-user \
    --disable-vnc-jpeg \
    --disable-vnc-sasl \
    --disable-docs \
    --audio-drv-list= \
    --without-default-devices \
    --enable-tools

%make_build

%install
cd build
%make_install

# RU: Удаляем ненужные графические иконки, desktop-файлы и прочее.
# EN: Remove unnecessary graphical icons, desktop files, etc.
find %{buildroot} \( -name '*.png' -o -name '*.bmp' -o -name '*.svg' -o -name 'qemu.desktop' \) -delete

# RU: Опциональная проверка (по умолчанию выключена).
# EN: Optional tests (disabled by default).
%if 0%{?with_check}
%check
make %{?_smp_mflags} check
%endif

%files
%defattr(-,root,root)
%{_bindir}/qemu-edid
%{_bindir}/qemu-img
%{_bindir}/qemu-io
%{_bindir}/qemu-nbd
%{_bindir}/qemu-storage-daemon
%{_bindir}/qemu-pr-helper
%{_bindir}/qemu-vmsr-helper

%{_datadir}/qemu
%{_libexecdir}/qemu-bridge-helper

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 10.1.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
