# Stabilize log-sum-exp: implementation

## What the example does

Subtract the maximum before exponentiation to reduce overflow. Inputs must be a nonempty list of finite numbers; an empty list has no maximum.

The public function is `solve(value)`. The JSON input contract can be seen in this concrete example:

```json
[
  1000,
  1001
]
```

Expected result:

```json
1001.3132616875182
```

Run `python3 example.py` for the Python representation of the result. `solution.py` contains the full implementation and can also be imported by another script.

## Scope

The function implements exactly the behavior described above. It does not perform network or filesystem access. Python exceptions indicate unsupported input; the next lesson turns them into a command-line error response. Review the limitations before reusing it in an application.
