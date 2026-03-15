#
# Conditional build:
%bcond_with	tests	# unit tests (too strictly depending on requests version)

Summary:	OpenTelemetry requests instrumentation
Summary(pl.UTF-8):	Narzędzia do pomiarów żądań dla OpenTelemetry
Name:		python3-opentelemetry-instrumentation-requests
%define	subver	b0
%define	rel	1
Version:	0.61
Release:	0.%{subver}.%{rel}
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/opentelemetry-instrumentation-requests/
Source0:	https://files.pythonhosted.org/packages/source/o/opentelemetry-instrumentation-requests/opentelemetry_instrumentation_requests-%{version}%{subver}.tar.gz
# Source0-md5:	e40d91c28ac19b9585497af41cfcf1a4
URL:		https://pypi.org/project/opentelemetry-instrumentation-requests/
BuildRequires:	python3-build
BuildRequires:	python3-hatchling
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
%if %{with tests}
BuildRequires:	python3-httpretty
BuildRequires:	python3-opentelemetry-api >= 1.12
BuildRequires:	python3-opentelemetry-api < 2
BuildRequires:	python3-opentelemetry-instrumentation = 0.61
BuildRequires:	python3-opentelemetry-semantic-conventions = 0.61
BuildRequires:	python3-opentelemetry-util-http = 0.61
# test asserts are bound to specific version of requests
BuildRequires:	python3-requests = 2.32.3
BuildRequires:	python3-requests >= 2.0
BuildRequires:	python3-requests < 3
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This library allows tracing HTTP requests made by the requests
library.

%description -l pl.UTF-8
Ta biblioteka pozwala śledzić żądania HTTP wykonywane przy użyciu
biblioteki reqests.

%prep
%setup -q -n opentelemetry_instrumentation_requests-%{version}%{subver}

%build
%py3_build_pyproject

%if %{with tests}
PYTHONPATH=$(pwd)/src \
%{__python3} -m unittest discover -s tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.rst
%{py3_sitescriptdir}/opentelemetry/instrumentation/requests
%{py3_sitescriptdir}/opentelemetry_instrumentation_requests-%{version}%{subver}.dist-info
