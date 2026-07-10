%global tl_name bibbreeze
%global tl_revision 76924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	A referencing package for automatically reconstructing bibliography data
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/biblatex-contrib/bibbreeze
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/bibbreeze.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/bibbreeze.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
Requires(pre):	texlive-tlpkg
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This LaTeX package, called BibBreeze written using LaTeX3, is a
referencing package that automates bibliography reconstruction,
eliminating manual effort in reference handling. It reorders
disorganized fields for bibliography entries, fills in missing fields,
and produces polished, referencing style-compliant bibliographies--
optimized for researchers, academics, and writers. Currently, the
package's referencing style is designed for APA (with both numeric and
author-year in-text citations) with more styles (Harvard, Chicago, AMA,
etc.) to come.

%prep
%setup -q -c -a1
rm -rf tlpkg
if [ -d RELOC ]; then
	cp -a RELOC/. .
	rm -rf RELOC
fi

%build

%install
mkdir -p %{buildroot}%{_datadir}/texmf-dist
# Flat tlnet layout: tex/ doc/ source/ fonts/ ... -> texmf-dist/
if [ -d texmf-dist ]; then
	cp -a texmf-dist/. %{buildroot}%{_datadir}/texmf-dist/
elif [ -d texmf ]; then
	mkdir -p %{buildroot}%{_datadir}/texmf
	cp -a texmf/. %{buildroot}%{_datadir}/texmf/
else
	for d in * .[!.]* ..?*; do
		[ -e "$d" ] || continue
		case "$d" in tlpkg|RELOC) continue ;; esac
		cp -a "$d" %{buildroot}%{_datadir}/texmf-dist/
	done
fi
rm -rf %{buildroot}%{_datadir}/texmf-dist/tlpkg

%files
%dir %{_datadir}/texmf-dist
%dir %{_datadir}/texmf-dist/doc
%dir %{_datadir}/texmf-dist/tex
%dir %{_datadir}/texmf-dist/doc/latex
%dir %{_datadir}/texmf-dist/tex/latex
%dir %{_datadir}/texmf-dist/doc/latex/bibbreeze
%dir %{_datadir}/texmf-dist/tex/latex/bibbreeze
%doc %{_datadir}/texmf-dist/doc/latex/bibbreeze/BibBreeze.tex
%doc %{_datadir}/texmf-dist/doc/latex/bibbreeze/README.md
%{_datadir}/texmf-dist/tex/latex/bibbreeze/BibBreeze.bbx
