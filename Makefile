LATEX 	  = latex -synctex=1
PDFLATEX  = pdflatex
XELATEX   = xelatex
DVIPS	  = dvips -e0
DVIPDFM   = dvipdfmx -q -V 5
PPOWER4   = ppower4
MPOST     = mpost
CP        = cp -a
PREVIEW   = open
MAKEINDEX = makeindex
BIBTEX    = biber

all:
	$(XELATEX) Cryptocoins.tex

bib:
	$(BIBTEX) Cryptocoins

idx:
	$(MAKEINDEX) -s IdxGen.ist -g Cryptocoins

dbl:
	$(XELATEX) Cryptocoins.tex
	$(XELATEX) Cryptocoins.tex

full:
	$(XELATEX) Cryptocoins.tex
	$(BIBTEX) Cryptocoins
	$(MAKEINDEX) -s IdxGen.ist -g Cryptocoins
	$(XELATEX) Cryptocoins.tex
	$(XELATEX) Cryptocoins.tex
