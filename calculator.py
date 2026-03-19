import math
import re
from fractions import Fraction
from utils import speak

# Global mode: "fraction" or "decimal"
CALC_MODE = "decimal"


def set_calc_mode(mode: str):
    """Change calculator output mode."""
    global CALC_MODE
    if mode in ["decimal", "fraction"]:
        CALC_MODE = mode
        speak(f"Calculator mode set to {mode}")
    else:
        speak("Invalid mode. Please say decimal or fraction.")


def format_result(value):
    """Format result based on current mode."""
    if CALC_MODE == "fraction":
        try:
            frac = Fraction(value).limit_denominator(1000)
            return frac
        except Exception:
            return round(value, 4)
    else:  # decimal mode
        return round(value, 4)


def calculate_expression(expression: str):
    """
    Convert natural phrases into Python math expressions and evaluate them.
    Supports:
      - square root of 16
      - sine of 90
      - cosine of 0
      - tangent of 45
      - standard math: 2+2, 5*3, etc.
    """

    expression = expression.lower().strip()
    result = None

    try:
        # === Dictionary of simple replacements ===
        replacements = {
            "square root of": "math.sqrt",
            "cosine of": "math.cos(math.radians",
            "tangent of": "math.tan(math.radians",
            "sine of": "math.sin(math.radians",
            "sign of": "math.sin(math.radians",
        }

       

        # Replace natural phrases with math functions
        for phrase, replacement in replacements.items():
            if phrase in expression:
                num_part = expression.split(phrase)[-1].strip()

                if "math.radians" in replacement:
                    # Build properly: math.cos(math.radians(30))
                    func = replacement.split("(")[0]  # e.g., math.cos
                    expr = f"{func}(math.radians({num_part}))"
                else:
                    expr = f"{replacement}({num_part})"

                result = eval(expr, {"__builtins__": {}}, {"math": math})
                break

        


        # === Fallback: normal math expression ===
        if result is None:
            allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
            result = eval(expression, {"__builtins__": {}}, allowed_names)

        # Format according to mode
        formatted = format_result(result)
        speak(f"The result is {formatted}")
        return formatted

    except Exception:
        speak("Sorry, I could not calculate that.")
        return None
