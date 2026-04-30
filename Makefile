.PHONY: setup data analyze test dashboard clean

setup:
	python -m pip install --upgrade pip
	python -m pip install -r requirements.txt

data:
	PYTHONPATH=src python -m healthcare_efficiency.load_data

analyze:
	PYTHONPATH=src python -m healthcare_efficiency.metrics
	PYTHONPATH=src python -m healthcare_efficiency.plots

test:
	PYTHONPATH=src pytest -q

dashboard:
	streamlit run dashboard/app.py

clean:
	rm -rf data/processed reports/*.csv reports/figures/*.png
