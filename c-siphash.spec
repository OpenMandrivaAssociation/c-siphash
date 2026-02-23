%define major 0
%define libname %mklibname c-siphash
%define devname %mklibname c-siphash -d

Name:		c-siphash
Version:	1.1.0
Release:	1
Summary:	Streaming-capable SipHash Implementation
License:	Apache-2.0 OR LGPL-2.1-or-later
Group:		System/Libraries
URL:		https://github.com/c-util/c-siphash
Source0:	https://github.com/c-util/c-siphash/archive/v%{version}/%{name}-%{version}.tar.gz

BuildSystem:	meson
BuildRequires:	glibc-devel
BuildRequires:	meson
BuildRequires:	ninja
BuildRequires:	pkgconfig
BuildRequires:	pkgconfig(libcstdaux-1) >= 1.5.0

%description
Streaming-capable SipHash Implementation.

%package -n %{libname}
Summary:	Streaming-capable SipHash Implementation
Group:		System/Libraries

%description -n %{libname}
Streaming-capable SipHash Implementation.

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}

%description -n %{devname}
Development files (Headers etc.) for %{name}.

%install -a
# upstream c-util tends to force static libs due to optimizing for
# subprojects usage: https://github.com/c-util/c-utf8/issues/8
rm -f %{buildroot}/%{_libdir}/libcsiphash-1.a

%check
%meson_test

%files -n %{libname}
%{_libdir}/*.so.%{major}*

%files -n %{devname}
%{_includedir}/%{name}.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/*
