Name:           fedorite-tools-recon
Version:        1.0
Release:        1%{?dist}
Summary:        Fedorite information gathering / reconnaissance tool collection
License:        MIT
BuildArch:      noarch

# Meta-package: ships no files, pulls in the recon tool set.
# All currently in Fedora's own repos (green ore).
Requires:       nmap
Requires:       masscan
Requires:       subfinder
Requires:       dnsenum
Requires:       dnsx
Requires:       whatweb

%description
This meta-package installs the Fedorite curated collection of information
gathering and reconnaissance tools (port scanning, subdomain and DNS
enumeration, web fingerprinting).

%files
# Intentionally empty: meta-package has no files of its own.

%changelog
* Fri Jun 19 2026 Kannan <kriskannan1712@gmail.com> - 1.0-1
- Initial reconnaissance meta-package
