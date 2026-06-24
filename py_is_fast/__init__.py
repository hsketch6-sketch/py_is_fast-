import ctypes  
import os  
import json  
import platform  
_base_dir = os.path.dirname(os.path.abspath(__file__))  
_system = platform.system()  
_lib_name = "ttalkkak_json.dll" if _system == "Windows" else None  
_dll_path = os.path.join(_base_dir, _lib_name) if _lib_name else ""  
_c_lib = None  
_engine_available = False  
if _dll_path and os.path.exists(_dll_path):  
    try:  
        _c_lib = ctypes.CDLL(_dll_path)  
        _c_lib.fast_json_batch_parse.argtypes = [ctypes.c_char_p, ctypes.c_int]  
        _c_lib.fast_json_batch_parse.restype = ctypes.c_double  
        _engine_available = True  
    except Exception: pass  
def loads(s, *args, **kwargs): return json.loads(s, *args, **kwargs)  
def dumps(obj, *args, **kwargs): return json.dumps(obj, *args, **kwargs)  
def fast_loads_batch_sum(single_json: str, total_iterations: int, chunk_size: int = 1_000_000) - 
    if not _engine_available:  
        py_sum = 0.0  
        for _ in range(total_iterations): py_sum += json.loads(single_json)["value"]  
        return py_sum  
    cpp_sum = 0.0  
    loops = total_iterations // chunk_size  
    remainder = total_iterations % chunk_size  
    if loops  
        chunk_string = (single_json + "\n") * chunk_size  
        encoded_chunk = chunk_string.encode('utf-8')  
        chunk_len = len(encoded_chunk)  
        for _ in range(loops): cpp_sum += _c_lib.fast_json_batch_parse(encoded_chunk, chunk_len)  
    if remainder  
        remainder_string = (single_json + "\n") * remainder  
        encoded_remainder = remainder_string.encode('utf-8')  
        cpp_sum += _c_lib.fast_json_batch_parse(encoded_remainder, len(encoded_remainder))  
    return cpp_sum 
