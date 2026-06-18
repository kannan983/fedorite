Name:           sqlmap
Version:        1.10.6
Release:        1%{?dist}
Summary:        Automatic SQL injection and database takeover tool
License:        GPL-2.0-only
URL:            https://sqlmap.org
# Native packaging of upstream's runnable tree (sqlmap vendors its own deps)
Source0:        https://github.com/sqlmapproject/sqlmap/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
Requires:       python3

%description
sqlmap is an open source penetration testing tool that automates the process
of detecting and exploiting SQL injection flaws and taking over database
servers. It ships with a powerful detection engine and many features for the
ultimate penetration tester.

%prep
%autosetup -n sqlmap-%{version}

%build
# Pure Python, nothing to compile.

%install
# Install upstream's runnable tree under /usr/share/sqlmap
mkdir -p %{buildroot}%{_datadir}/sqlmap
cp -a . %{buildroot}%{_datadir}/sqlmap/
rm -rf %{buildroot}%{_datadir}/sqlmap/.git*

# Fedora forbids ambiguous "#!/usr/bin/env python" shebangs; make them explicit.
find %{buildroot}%{_datadir}/sqlmap -type f -name '*.py' \
  -exec sed -i '1s@^#!/usr/bin/env python$@#!/usr/bin/python3@' {} +

# Thin launcher on PATH
mkdir -p %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/sqlmap <<'EOF'
#!/bin/sh
exec /usr/bin/python3 %{_datadir}/sqlmap/sqlmap.py "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/sqlmap

%files
%{_datadir}/sqlmap/
%{_bindir}/sqlmap

%changelog
* Thu Jun 18 2026 Kannan <kriskannan1712@gmail.com> - 1.10.6-1
- Initial Fedorite package of sqlmap
