Name:           fedorite-tools
Version:        1.0
Release:        1%{?dist}
Summary:        Fedorite — the complete security tool collection
License:        MIT
BuildArch:      noarch

# The "everything" tool-belt: pulls in every Fedorite category meta-package.
Requires:       fedorite-tools-web
Requires:       fedorite-tools-recon

%description
This meta-package installs every Fedorite tool category at once (web
application hacking, reconnaissance, and any future categories). Installing it
gives a fully-loaded Fedorite toolset; the category meta-packages can also be
installed individually.

%files
# Intentionally empty: meta-package has no files of its own.

%changelog
* Fri Jun 19 2026 Kannan <kriskannan1712@gmail.com> - 1.0-1
- Initial top-level "everything" meta-package (web + recon)
