Name:           fedorite-kde-theme
Version:        1.0
Release:        1%{?dist}
Summary:        Fedorite KDE Plasma look — wallpaper, color scheme and rose accent
License:        MIT
BuildArch:      noarch

Source0:        fedorite.png
Source1:        Fedorite.colors
Source2:        apply-theme
Source3:        fedorite-apply-theme.desktop
Source4:        metadata.json

# plasma-apply-colorscheme / plasma-apply-wallpaperimage / kwriteconfig6
Requires:       plasma-workspace

%description
The Fedorite visual identity for KDE Plasma: the Fedorite wallpaper (dark
"shaft" with a rose faceted gem), the Fedorite color scheme, and the fedorite
-rose accent. A first-login helper applies the look once per user, leaving
users free to customize afterwards. All files live in Fedorite-owned paths, so
this package never conflicts with Fedora's KDE defaults.

%install
# Wallpaper as a proper Plasma wallpaper package
install -Dpm0644 %{SOURCE0} %{buildroot}%{_datadir}/wallpapers/Fedorite/contents/images/1920x1080.png
install -Dpm0644 %{SOURCE4} %{buildroot}%{_datadir}/wallpapers/Fedorite/metadata.json
# also expose it as the package screenshot/thumbnail
install -Dpm0644 %{SOURCE0} %{buildroot}%{_datadir}/wallpapers/Fedorite/contents/screenshot.png

# Color scheme
install -Dpm0644 %{SOURCE1} %{buildroot}%{_datadir}/color-schemes/Fedorite.colors

# First-run applier + its autostart entry
install -Dpm0755 %{SOURCE2} %{buildroot}%{_libexecdir}/fedorite/apply-theme
install -Dpm0644 %{SOURCE3} %{buildroot}%{_sysconfdir}/xdg/autostart/fedorite-apply-theme.desktop

%files
%{_datadir}/wallpapers/Fedorite/
%{_datadir}/color-schemes/Fedorite.colors
%{_libexecdir}/fedorite/apply-theme
%{_sysconfdir}/xdg/autostart/fedorite-apply-theme.desktop

%changelog
* Sat Jun 20 2026 Kannan <kriskannan1712@gmail.com> - 1.0-1
- Initial Fedorite KDE theme: wallpaper, color scheme, rose accent, first-run applier
