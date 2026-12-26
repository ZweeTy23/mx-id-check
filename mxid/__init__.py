"""Validate Mexican RFC and CURP identifiers. Standard library only."""
from .curp import validate_curp
from .rfc import validate_rfc

__all__ = ["validate_curp", "validate_rfc"]
__version__ = "0.1.0"
