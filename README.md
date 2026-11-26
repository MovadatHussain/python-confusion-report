# confusion-report

Compute precision and recall separately for each classification label.

Input pairs contain the actual and predicted string labels. Undefined ratios are returned as null.

## Run

Python 3.10 or newer, standard library only. From this folder:

```sh
python app.py example.json
python -m unittest -v
```

See [the sample input](example.json) and [expected report](expected.json). The tool reads one local file and prints JSON. Calculations are in `run` in [app.py](app.py).
