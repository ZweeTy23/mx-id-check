# mx-id-check

Valida RFC y CURP de Mexico sin dependencias. Revisa formato, fecha, clave de estado y digito verificador.

Sirve para formularios de alta de clientes, facturacion y limpieza de bases de datos.

## Uso

```bash
python -m mxid rfc GODE561231GR8
python -m mxid curp HEGG560427MVZRRL04 --json
```

Codigo de salida: 0 si todo es valido, 1 si alguno no.

```python
from mxid import validate_rfc, validate_curp

validate_rfc("GODE561231GR8")   # {"valid": True, "type": "fisica", "errors": []}
validate_curp("HEGG560427MVZRRL04")
```

## Limites

- Comprueba que el formato y el digito sean correctos. No confirma que la persona exista ni que el RFC este activo ante el SAT.
- No revisa palabras inconvenientes ni la homoclave contra el SAT.

## Pruebas

```bash
python -m unittest discover -s tests
```

Licencia MIT.
