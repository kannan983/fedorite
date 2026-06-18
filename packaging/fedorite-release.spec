Name:           fedorite-release
Version:        44
Release:        2%{?dist}
Summary:        Fedorite repository configuration and keys
License:        MIT
BuildArch:      noarch
Source0:        fedorite.repo

%description
Installs the dnf repository configuration that wires a Fedora system to the
Fedorite tools repository. Installing this package is all that is required for
"dnf install fedorite-tools-*" and "dnf upgrade" to find Fedorite tools.

%install
mkdir -p %{buildroot}%{_sysconfdir}/yum.repos.d
install -m0644 %{SOURCE0} %{buildroot}%{_sysconfdir}/yum.repos.d/fedorite.repo

%files
%config(noreplace) %{_sysconfdir}/yum.repos.d/fedorite.repo

%changelog
* Thu Jun 18 2026 Kannan <kriskannan1712@gmail.com> - 44-2
- Point repo at the public COPR (kannan-08/fedorite-tools), enable GPG checks

* Thu Jun 18 2026 Kannan <kriskannan1712@gmail.com> - 44-1
- Initial Fedorite release/repo configuration package
