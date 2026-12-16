.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara966 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara966 demo

grafico:
	./bin/ara966 grafico assets/grafico.svg

serve:
	./bin/ara966 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara966 grafico /tmp/ara966-grafico-check.svg
	diff assets/grafico.svg /tmp/ara966-grafico-check.svg
	./bin/ara966 demo > /dev/null
	./bin/ara966 analisar exemplo/paisagem.json > /dev/null

clean:
	find . -name __pycache__ -type d -exec rm -rf {} +
