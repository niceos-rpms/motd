%define commit0 a152954dcf0583a6efd1af31c42f9e27e6a15bea

Name:           motd
Version:        0.1.3
Release:        1%{?dist}
Summary:        Message of the day for system users
Summary(ru):    Сообщение дня для пользователей системы
License:        GPL-2.0-only
URL:            http://github.com/rtnpro/fedora-motd

Source0:        motdgen-master.tar.gz
Source1:        03-niceos.sh

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-xml
BuildRequires:  systemd-devel

Requires:       /bin/grep
Requires:       Linux-PAM
Requires:       python3
Requires:       systemd

%description
MOTD (Message of the Day) is a utility that displays a message when users log in.
It allows administrators to publish welcome text and important notifications.
The package includes scripts and configuration files to generate and show a
dynamic MOTD.

%description -l ru
MOTD (Message of the Day) — утилита для отображения сообщения при входе в систему.
Она позволяет администраторам настраивать приветственные сообщения и важные
уведомления для пользователей. Пакет включает скрипты и конфигурационные файлы
для генерации и отображения динамического MOTD.

%prep
%autosetup -p1 -n motdgen-master

%build
%py3_build

%install
%{__python3} setup.py install -O1 --skip-build --install-data=%{_datadir} --root %{buildroot}

# RU: Создаём tmpfiles-конфигурацию для каталога состояния.
# EN: Create tmpfiles configuration for runtime state directory.
mkdir -p %{buildroot}%{_tmpfilesdir}
echo "d /run/motdgen 0755 root root" > %{buildroot}%{_tmpfilesdir}/motd.conf

install -D -m 0755 %{SOURCE1} %{buildroot}%{_sysconfdir}/motdgen.d/01-niceos.sh

%triggerin -- shadow
[ $1 -eq 1 ] && [ $2 -eq 1 ] || exit 0
echo "Установка motd/shadow, добавление конфигурации в /etc/pam.d/sshd" >&2
grep -q '^\s*session\s*include\s*motdgen.*$' %{_sysconfdir}/pam.d/sshd \
    || echo "session include motdgen" >> %{_sysconfdir}/pam.d/sshd

%triggerun -- shadow
[ $1 -eq 0 ] && [ $2 -eq 1 ] || exit 0
echo "Удаление motd/shadow, восстановление /etc/pam.d/sshd" >&2
sed -i '/^\s*session\s*include\s*motdgen.*$/d' %{_sysconfdir}/pam.d/sshd || exit 0

%postun
[ $1 -eq 0 ] || exit 0
rm -rf %{_localstatedir}/run/motdgen

%files
%defattr(-,root,root)
%doc README.md

%{_bindir}/motdgen

%config(noreplace) %{_sysconfdir}/pam.d/motdgen
%config(noreplace) %{_sysconfdir}/motdgen.d/*
%config(noreplace) %{_sysconfdir}/profile.d/motdgen.sh

%config(noreplace) %{_sysconfdir}/systemd/system/motdgen.service
%config(noreplace) %{_sysconfdir}/systemd/system/motdgen-cache-updateinfo.service
%config(noreplace) %{_sysconfdir}/systemd/system/motdgen-cache-updateinfo.timer

%config(noreplace) %{_tmpfilesdir}/motd.conf

%{python3_sitelib}/*

%exclude %{_sysconfdir}/motdgen.d/01-uptime.sh

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 0.1.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
