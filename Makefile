.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1054 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1054 demo
grafico:
	./bin/ara1054 grafico assets/grafico.svg
serve:
	./bin/ara1054 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1054 grafico /tmp/ara1054-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1054-grafico-check.svg
	./bin/ara1054 demo > /dev/null
	./bin/ara1054 simulate exemplo/cenario.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
