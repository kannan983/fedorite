Name:           fedorite-tools-web
Version:        1.1
Release:        1%{?dist}
Summary:        Fedorite web application hacking tool collection
License:        MIT
BuildArch:      noarch

# Meta-package: it ships no files, it only pulls in a curated tool set.
# Tools already in Fedora repos (ffuf/gobuster/nuclei/whatweb) + Fedorite repo (sqlmap).
Requires:       sqlmap
Requires:       dalfox
Requires:       ffuf
Requires:       gobuster
Requires:       nuclei
Requires:       whatweb

%description
This meta-package installs the Fedorite curated collection of web application
hacking tools. Installing it pulls in every tool in the category; removing it
leaves the tools in place (they are independent packages).

%files
# Intentionally empty: meta-package has no files of its own.

%changelog
* Fri Jun 19 2026 Kannan <kriskannan1712@gmail.com> - 1.1-1
- Add dalfox (XSS scanner) to the web tool-belt

* Thu Jun 18 2026 Kannan <kriskannan1712@gmail.com> - 1.0-1
- Initial web application hacking meta-package
