Name:           hwdata
Version:        0.409
Release:        1%{?dist}
Summary:        Hardware identification and configuration data
Summary(ru):    Данные о системном оборудовании
License:        GPLv2+
URL:            https://github.com/vcrhonek/hwdata
Source0:        https://github.com/vcrhonek/hwdata/archive/v%{version}/hwdata-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

%description
Hardware data files, including lists of PCI, USB, PnP and other device identifiers.
These databases are used by the system to identify and configure hardware.

%description -l ru
Данные об оборудовании, включая списки идентификаторов PCI, USB, PnP и других устройств.
Эти базы используются системой для идентификации и настройки оборудования.

%package devel
Summary:        Development files for hwdata
Summary(ru):    Файлы для разработки для пакета hwdata
Requires:       %{name} = %{version}

%description -n %{name}-devel
This package contains development files used by software that relies on hwdata.

%description -l ru -n %{name}-devel
Подпакет содержит файлы для разработки, необходимые ПО, которое использует данные hwdata.

%prep
%autosetup -n %{name}-%{version}

%build
%configure --prefix=%{_prefix} --disable-blacklist
%make_build

%install
%make_install

sed -i 's/Red Hat, Inc./ООО НАЙС СОФТ ГРУПП/g' %{buildroot}%{_datadir}/hwdata/pnp.ids

grep -q '^NCSGP	ООО НАЙС СОФТ ГРУПП$' %{buildroot}%{_datadir}/hwdata/pnp.ids || \
  echo -e 'NCSGP\tООО НАЙС СОФТ ГРУПП' >> %{buildroot}%{_datadir}/hwdata/pnp.ids

%files
%license LICENSE
%{_datadir}/hwdata

%files devel
%{_datadir}/pkgconfig/hwdata.pc

%changelog
* Tue Jul 07 2026 NiceOS Team <support@niceos.ru> - 0.409-1
- EN: Update to upstream version 0.409.
- RU: Обновление до upstream-версии 0.409.


* Sun May 24 2026 NiceOS Team <support@niceos.ru> - 0.407-1
- EN: - Update hwdata to 0.407.
- Refresh PCI and vendor ID data.
- RU: - Обновить hwdata до 0.407.
- Обновить данные идентификаторов PCI и вендоров.


* Tue Apr 28 2026 NiceOS Team <support@niceos.ru> - 0.406-1
- EN: Update hwdata to 0.406 with updated PCI and vendor IDs
- RU: Обновление hwdata до версии 0.406 с актуализацией идентификаторов PCI и вендоров


* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 0.403-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
