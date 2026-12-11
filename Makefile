# Local analysis by pytest, coverage run pytest, and badge generation.
#
# This Makefile presumes an activated virtual environment of Python and an
# internet connection to resolve the dependencies (rule `analysis_setup`).
# In contrast to e.g., the coverage badge by coveralls, the setup here
# does not rely on a separate account, nor a GitHub token to work.  By
# flag `-l`, the badges are created locally, independent of genbadge's
# default to reach out for shields.io.

default:
	@echo "Tap the tabulator key twice to display the options available."

analysis_setup:
	pip install pytest coverage genbadge[tests,coverage] pyclean

coverage_analysis:
	coverage run --include=src/* -m pytest -v
coverage_badge:
	coverage report && coverage xml && coverage html
	genbadge coverage -i coverage.xml -lv

pytest_analysis:
	pytest --rootdir=src --cache-clear --junitxml=junit.xml -v
pytest_badge:
	genbadge tests -i junit.xml -lv

remove_all_but_the_badges:
	-rm -r __pycache__
	-rm -r tests/__pycache__
	-rm *.xml

	-rm .coverage
	-rm -r htmlcov

	-rm -r reports

	-pyclean . --debris
	-rm error.log
