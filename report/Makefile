.PHONY: all figures clean

all:
	env LC_ALL=C LC_CTYPE=C LANG=C latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -jobname=Group17_Clustering_Report -outdir=build main.tex
	cp build/Group17_Clustering_Report.pdf Group17_Clustering_Report.pdf

figures:
	../.venv/bin/python export_figures.py

clean:
	env LC_ALL=C LC_CTYPE=C LANG=C latexmk -c -outdir=build -jobname=Group17_Clustering_Report main.tex
