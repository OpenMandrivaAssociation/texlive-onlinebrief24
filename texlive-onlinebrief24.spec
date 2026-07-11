%global tl_name onlinebrief24
%global tl_revision 78738

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	LaTeX class for DIN 5008 type-B business letters for use with onlinebrief24.de
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/onlinebrief24
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/onlinebrief24.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/onlinebrief24.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a LaTeX letter class based on KOMA-Script scrlttr2. It is
calibrated against the onlinebrief24.de letter specifications and
provides: a plain letter layout a modern layout with header, footer, and
accent colors a guides mode for technical layout inspection validated
address-window inputs verified pdfLaTeX, XeLaTeX, LuaLaTeX workflows The
package currently supports one letter per document as the hardened use
case. Onlinebrief24.de is a hybrid mail service for business customers:
documents are submitted digitally, and the service handles printing,
enveloping, franking, and postal delivery. The trademark holders have
formally authorized the maintainer to use the Onlinebrief24 mark in
connection with this LaTeX class.

