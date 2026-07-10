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
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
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

