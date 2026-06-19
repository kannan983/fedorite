Name:           dalfox
Version:        3.1.0
Release:        1%{?dist}
Summary:        Powerful open-source XSS scanner and automation utility
License:        MIT
URL:            https://github.com/hahwul/dalfox
Source0:        https://github.com/hahwul/dalfox/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

# dalfox v3 is a Rust rewrite (edition 2024, needs rustc >= 1.93; F44 ships 1.96).
# TLS is rustls+ring (pure Rust) — no OpenSSL needed, only a C compiler for ring.
BuildRequires:  cargo
BuildRequires:  gcc
BuildRequires:  perl-interpreter

# A single self-contained Rust binary; skip debuginfo extraction.
%global debug_package %{nil}

%description
Dalfox is a powerful open-source XSS scanner and utility focused on automation.
It covers parameter analysis, scanning, and verification of cross-site scripting
flaws, and is designed to slot into larger testing pipelines.

%prep
%autosetup -n dalfox-%{version}

%build
cargo build --release --locked

%install
install -Dpm0755 target/release/dalfox %{buildroot}%{_bindir}/dalfox

%files
%license LICENSE.txt
%doc README.md
%{_bindir}/dalfox

%changelog
* Fri Jun 19 2026 Kannan <kriskannan1712@gmail.com> - 3.1.0-1
- Initial Fedorite package of dalfox (Rust rewrite)
