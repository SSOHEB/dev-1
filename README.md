# Order dispatch

Plan the cartons needed to dispatch an order.

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements-test.txt
python -m pip install --no-build-isolation -r requirements.txt
python -m dispatch 25 --capacity 12
python -m pytest -q
```
