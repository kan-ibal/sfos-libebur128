Name:           libebur128
Version:        1.2.6
Release:        1
Summary:        Library implementing the EBU R128 loudness standard
License:        MIT
URL:            https://github.com/jiixyj/libebur128
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        bit_cast_compat.hpp

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig

%description
libebur128 is a library that implements the EBU R 128 standard for
loudness normalisation. It supports all samplerates by recalculation of
the filter coefficients and performs true peak scanning via an integrated
polyphase FIR resampler.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains header files, pkg-config metadata,
and linker symlinks for developing applications that use %{name}.

%prep
%autosetup -n %{name}-%{version}

%build
export CXXFLAGS="%{optflags} -include %{SOURCE1}"
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_LIBDIR=%{_lib} \
    -DBUILD_SHARED_LIBS=ON \
    -DENABLE_INTERNAL_QUEUE_H=OFF \
    -DENABLE_TESTS=OFF \
    -DBUILD_TESTING=OFF
%make_build

%install
%make_install
if [ ! -f COPYING ] && [ -f "%{_sourcedir}/../COPYING" ]; then
    cp -p "%{_sourcedir}/../COPYING" COPYING
fi


%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%license COPYING
%{_libdir}/libebur128.so.1
%{_libdir}/libebur128.so.1.*

%files devel
%{_includedir}/ebur128.h
%{_libdir}/libebur128.so
%{_libdir}/pkgconfig/libebur128.pc

%changelog
* Sat Dec 12 2026 Packager <kan-ibal@kan-ibal@users.noreply.github.com> - 1.2.6-1
- Initial Sailfish OS package for libebur128 1.2.6 (armv7hl and aarch64)
