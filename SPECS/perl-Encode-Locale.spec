Name:           perl-Encode-Locale
Version:        1.05
Release:        1%{?dist}
Summary:        Determine the locale encoding
Summary(ru):    Определение кодировки локали в Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Encode-Locale
Source0:        https://cpan.metacpan.org/authors/id/G/GA/GAAS/Encode-Locale-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Фильтр: не тянуть неявную зависимость perl(Encode) без версии (версия задана явно).
# EN: Filter: avoid an auto-added perl(Encode) dependency without version (we require it explicitly with version).
%{?perl_default_filter}
%global         __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(Encode\\)$

# RU: Инструменты сборки.
# EN: Build tooling.
BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Зависимости модуля (используются при сборке и во время выполнения).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(base)
BuildRequires:  perl(Encode) >= 2
BuildRequires:  perl(Encode::Alias)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Рекомендуемая зависимость: определение кодировки через langinfo (на Linux актуально).
# EN: Recommended: locale encoding via langinfo (relevant on Linux).
BuildRequires:  perl(I18N::Langinfo)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(Test::More)
BuildRequires:  perl(utf8)

# RU: Явные runtime-зависимости.
# EN: Explicit runtime dependencies.
Requires:       perl(Encode) >= 2
Requires:       perl(I18N::Langinfo)
Requires:       perl(warnings)

%description
Encode::Locale helps determine the encoding implied by the current locale and
provides helpers so Perl programs can decode byte strings from the outside
world into Unicode and encode them back when writing output.

This is useful because many external interfaces remain byte-oriented
(terminals, files, environment variables), while internal processing is best
done using Unicode strings.

%description -l ru
Encode::Locale помогает корректно определить, какую кодировку использует текущая
локаль (например, для STDIN/STDOUT/ARGV), и тем самым правильно декодировать
входящие байтовые строки в Unicode и кодировать их обратно при выводе.

Это особенно важно, потому что многие интерфейсы Perl с внешним миром остаются
байтовыми (терминал, файлы, переменные окружения), а внутри приложения удобнее и
безопаснее работать с Unicode-строками.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
BuildArch:      noarch
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl(Test::Harness)

%description -n %{name}-tests
Tests shipped with %{name}. Execute them with:
"%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Набор тестов из %{name}. Запуск:
«%{_libexecdir}/%{name}/test».

%prep
%setup -q -n Encode-Locale-%{version}

# RU: Помогаем генераторам распознать perl-скрипты тестов (shebang + исполняемый бит).
# EN: Help generators recognize Perl test scripts (shebang + executable bit).
for F in t/*.t; do
    %{__perl} -i -MConfig -ple \
      'print $Config{startperl} if $. == 1 && !s{\A#!\s*perl}{$Config{startperl}}' "$F"
    chmod 0755 "$F"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

# RU: Укладываем тесты в libexec для запуска после установки.
# EN: Install tests into libexec for optional post-install execution.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/t

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} && exec prove -I . -j "$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)" t
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files  -f %{name}.files
%doc Changes README

%files tests
%{_libexecdir}/%{name}

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.05-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
