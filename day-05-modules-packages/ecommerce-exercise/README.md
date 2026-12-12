# ecommerce

Reads product, order and invoice from a json file.

    python -m ecommerce data/ecommerce.json

tests:

    PYTHONPATH=. python tests/test_smoke.py
    python -m unittest discover -s tests -p "test_ecommerce.py"

build the wheel:

    python -m build --wheel
