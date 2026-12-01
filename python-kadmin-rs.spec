%undefine _debugsource_packages

Name:		python-kadmin-rs
Version:	0.7.2
Release:	1
Summary:	Python interface to the Kerberos administration API
License:	MIT
Group:		Development/Python
URL:		https://github.com/authentik-community/kadmin-rs
Source0:	python-kadmin-rs-%{version}.tar.xz
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	pkgconfig(krb5)
BuildRequires:	clang
BuildRequires:	clang-devel
BuildRequires:	rust
BuildRequires:	cargo
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(maturin)
# dlopen. build.rs records these SONAMEs from the krb5 it finds.
Requires:	libkadm5clnt_mit.so.12()(64bit)
Requires:	libkadm5srv_mit.so.12()(64bit)

%description
Python module kadmin, from the python-kadmin-rs crate. Built against MIT
Kerberos only. authentik uses it to administer Kerberos principals.

%prep
%setup -q -n python_kadmin_rs-%{version}
rm -f rust-toolchain.toml
# Cooker is Python 3.15. Upstream still rejects it.
sed -i 's/requires-python = ">=3.11,<3.15"/requires-python = ">=3.11"/' pyproject.toml
# OpenMandriva ships MIT Kerberos. Heimdal headers are not required.
sed -i 's/default = \["mit_client", "mit_server", "heimdal_client", "heimdal_server"\]/default = ["mit_client", "mit_server"]/' Cargo.toml

%build -p
unset RUSTFLAGS
unset CARGO_ENCODED_RUSTFLAGS
export CARGO_NET_OFFLINE=true
export CARGO_HOME=$PWD/cargo-home
export CC=clang
export CXX=clang++
export LIBCLANG_PATH=%{_libdir}
export PYO3_PYTHON=%{_bindir}/python

%files
%license LICENSE
%doc README.md
%{python_sitearch}/kadmin
%{python_sitearch}/python_kadmin_rs-%{version}.dist-info
