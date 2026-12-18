# ara1690 — 3D Printing Science Lab

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Calibrate the cube, trust the part.

## What it does

3D Printing Science Lab: 3D printing materials and calibration laboratory: dimensional error, shrinkage, flow correction and best temperature from a calibration cube and temp tower. Trilingual interface (English default, Português, Español) with saved preference, dark premium UI (layer stack printer, accent #fb923c), local-first on `127.0.0.1:16900`, standard library only (Python), zero dependencies.

## Real demo output

```bash
./bin/ara1690 demo
./bin/ara1690 analyze exemplo/exemplo.json
```

```json
{
  "agent": "ara1690",
  "count": 7,
  "score": 93.43,
  "material": "PLA",
  "axes": {
    "x": {
      "expected": 20.0,
      "measured": 20.24,
      "error_percent": 1.2
    },
    "y": {
      "expected": 20.0,
      "measured": 19.9,
      "error_percent": -0.5
    },
    "z": {
      "expected": 20.0,
      "measured": 20.1,
      "error_percent": 0.5
    }
  },
  "mean_abs_error_percent": 0.73,
  "shrinkage_percent": 0.39,
  "recommended_flow_percent": 99.61,
  "best_temp_c": 210,
  "metrics": [
    {
      "label": "mean abs error %",
      "value": 0.73
    },
    {
      "label": "shrinkage %",
      "value": 0.39
    },
    {
      "label": "recommended flow %",
      "value": 99.61
    },
    {
      "label": "best temp C",
      "value": 210
    },
    {
      "label": "score",
      "value": 93.43
    }
  ],
  "notes": [
    "recommended flow = current flow * mean(expected/measured)"
  ]
}
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

```bash
./bin/ara1690 serve   # http://127.0.0.1:16900
./bin/ara1690 --version
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1690","porta":16900}`
- `GET /api/demo` → demo input + result
- `POST /api/analyze` → JSON input (see `exemplo/exemplo.json`) → result JSON

## Tests

`make check` runs the test suite (including EN/PT/ES dictionary parity and README links), regenerates the chart and diffs it byte-for-byte, and runs demo + analyze on the example. Offline and deterministic.

## Privacy

Binds only to `127.0.0.1:16900`. No external network, CDN, accounts or telemetry; your JSON never leaves your machine.

## Honest limits

Local educational/organizational tool with deterministic demo data (reference date 2026-12-18). It does not replace professional, laboratory, academic or official guidance; verify inputs and conclusions independently. No external network, accounts or telemetry.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
