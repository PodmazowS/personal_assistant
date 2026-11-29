from functools import wraps


def input_error(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError as e:
            return f"[red]Error:[/red] Contact {e} does not exist."
        except ValueError as e:
            return f"[red]Error:[/red] {e}"
        except IndexError as e:
            message = str(e) if str(e) else "Not enough arguments provided."
            return f"[red]Error:[/red] {message}"

    return wrapper
