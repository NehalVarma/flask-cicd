install:
	pip install -r requirements.txt

test:
	pytest test_app.py -v

lint:
	flake8 app.py --max-line-length=100

format:
	black .

run:
	python app.py

docker-build:
	docker build -t flask-app .

docker-run:
	docker run -p 5000:5000 flask-app
