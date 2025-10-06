# glider-helpers

Helper functions and compilation tool for Glider.

## compile.py

Compiles Python files by resolving all local imports into a single file, ready to copy/paste into the Glider.

### Usage

```bash
python3 compile.py test/erc20mintburn.py
```

This will output the compiled code with all dependencies inlined.

### Testing

```bash
pytest test/test_compile.py
```
