"""Conservative process-tree admission estimate, not an OS memory limit."""
import os
import psutil

BUDGET=10*1024**3
THRESHOLD=BUDGET*85//100
HOST_RESERVE=2*1024**3

def snapshot():
    vm=psutil.virtual_memory()
    processes={}
    incomplete=False
    try:
        root=psutil.Process(os.getpid())
        for p in [root]+root.children(recursive=True):
            processes[p.pid]=p
        # Count all visible Ollama processes conservatively, including shared ones.
        for p in psutil.process_iter(["name"]):
            if "ollama" in (p.info.get("name") or "").lower():
                processes[p.pid]=p
                for child in p.children(recursive=True):
                    processes[child.pid]=child
    except (psutil.Error,OSError):
        incomplete=True
    rss=0
    for p in processes.values():
        try:
            rss+=p.memory_info().rss
        except (psutil.Error,OSError):
            incomplete=True
    return {"budget_bytes":BUDGET,"threshold_bytes":THRESHOLD,
            "estimated_rss_bytes":rss,"host_available_bytes":vm.available,
            "host_percent":vm.percent,"process_count":len(processes),
            "measurement_incomplete":incomplete,
            "admit":not incomplete and rss<THRESHOLD and vm.available>=HOST_RESERVE and vm.percent<85}

def require_capacity():
    result=snapshot()
    if not result["admit"]:
        raise RuntimeError("RESOURCE_PRESSURE")
    return result
