# Worker candidate
Project tasks are claimed atomically and linked to runner results. Opt-in in-process loop alternates project and schedule ticks every 30 seconds. Single web worker required. Running records can be inspected but are not automatically retried after crash. No leases, retry policy, UI or live acceptance yet. Tests not executed.
