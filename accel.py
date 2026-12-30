import numba
import ray
from functools import wraps


def init():
    ray.init(ignore_reinit_error=True)


def accel(njit=True, parallelize=True):
    def decorator(func):
        # Compilation préparée une seule fois
        compiled = numba.njit(func) if njit else func

        if not parallelize:
            return compiled

        # Ray n'accepte pas directement un objet Numba : on l'enveloppe
        @wraps(func)
        def task(*args, **kwargs):
            return compiled(*args, **kwargs)
        
        remote_task = ray.remote(task)

        @wraps(func)
        def wrapper(*args, **kwargs):
            # Renvoie une référence, à lire avec ray.get()
            return func(*args, **kwargs)
            return remote_task.remote(*args, **kwargs)

        return wrapper
    return decorator

