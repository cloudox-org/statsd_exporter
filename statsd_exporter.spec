%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name:    statsd_exporter
Version: 0.31.0
Release: 2%{?dist}
Summary: Prometheus exporter for StatsD metrics
License: ASL 2.0
URL:     https://github.com/prometheus/statsd_exporter

Source0: https://github.com/prometheus/statsd_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Exporter receives StatsD-style metrics and exports them as Prometheus metrics.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.31.0-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix spec typos and normalize summary/changelog
* Tue Sep 22 2026 Ivan Garcia <igarcia@cloudox.org> - 0.31.0-1
- Bump version to 0.31.0
* Wed Jun 10 2026 Ivan Garcia <igarcia@cloudox.org> - 0.30.0-1
- Initial packaging for the 0.30.0 branch
