"""Folder-queue worker: run shell jobs that appear in a shared folder, such as a Google Drive folder mounted in Colab.

    python nontheorems/worker.py BRIDGE_DIR [--slots N] [--work DIR]

Standard library only, so it runs without installing the package. The folder protocol (all paths inside BRIDGE_DIR):

    jobs/NAME.sh     a bash job; started once, in name order, when a slot is free
    jobs/NAME.kill   stop job NAME
    out/NAME.txt     the job's output (stdout and stderr), copied out every minute while it runs
    out/NAME.done    exit code and run time, written when the job ends
    status.txt       heartbeat: time, cores, memory, disk, running and finished jobs
    STOP             stop the worker and every running job

A job whose out/NAME.txt already exists is never started again, so restarting the worker does not repeat work; to rerun
a job, give it a new name. Jobs run on local disk (--work, default /content/work) with REPO and BIN set in their
environment, and only their output goes to the shared folder."""
import argparse
import os
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone

COPY_EVERY = 60      # seconds between output copies and heartbeats
POLL_EVERY = 15      # seconds between looks at jobs/


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def meminfo():
    try:
        m = dict(l.split(":", 1) for l in open("/proc/meminfo"))
        kb = lambda k: int(m[k].split()[0])
        return f"memory {kb('MemAvailable') // 1024} MB free of {kb('MemTotal') // 1024} MB"
    except (OSError, KeyError, ValueError):
        return "memory unknown"


class Worker:
    def __init__(self, bridge, slots, work):
        self.bridge, self.slots, self.work = bridge, slots, work
        self.jobs, self.out = os.path.join(bridge, "jobs"), os.path.join(bridge, "out")
        self.logs = os.path.join(work, "logs")
        for d in (self.jobs, self.out, self.logs):
            os.makedirs(d, exist_ok=True)
        self.running = {}        # name -> (Popen, start time)
        self.finished = []       # (name, exit code, seconds)
        self.last_copy = 0.0

    def log(self, msg):
        print(f"[{now()}] {msg}", flush=True)

    def pending(self):
        try:
            names = sorted(f[:-3] for f in os.listdir(self.jobs) if f.endswith(".sh"))
        except OSError as e:
            self.log(f"cannot list jobs/: {e}")
            return []
        return [n for n in names if n not in self.running and not os.path.exists(os.path.join(self.out, n + ".txt"))]

    def start(self, name):
        src, local = os.path.join(self.jobs, name + ".sh"), os.path.join(self.logs, name + ".sh")
        try:
            shutil.copyfile(src, local)
            open(os.path.join(self.out, name + ".txt"), "w").write(f"# started {now()}\n")
        except OSError as e:
            self.log(f"cannot start {name}: {e}")
            return
        logf = open(os.path.join(self.logs, name + ".txt"), "w")
        logf.write(f"# started {now()}\n")
        logf.flush()
        p = subprocess.Popen(["bash", local], cwd=self.work, stdout=logf, stderr=subprocess.STDOUT,
                             stdin=subprocess.DEVNULL, start_new_session=True, env=os.environ.copy())
        self.running[name] = (p, time.time())
        self.log(f"started {name} (pid {p.pid})")

    def stop(self, name, why):
        p, _ = self.running[name]
        try:
            os.killpg(p.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        self.log(f"stopped {name}: {why}")

    def copy_out(self, name):
        try:
            shutil.copyfile(os.path.join(self.logs, name + ".txt"), os.path.join(self.out, name + ".txt"))
        except OSError as e:
            self.log(f"cannot copy output of {name}: {e}")

    def reap(self):
        for name, (p, t0) in list(self.running.items()):
            if os.path.exists(os.path.join(self.jobs, name + ".kill")) and p.poll() is None:
                self.stop(name, "kill file")
                p.wait()
            rc = p.poll()
            if rc is None:
                continue
            secs = int(time.time() - t0)
            with open(os.path.join(self.logs, name + ".txt"), "a") as f:
                f.write(f"# finished {now()}, exit {rc}, {secs} s\n")
            self.copy_out(name)
            try:
                open(os.path.join(self.out, name + ".done"), "w").write(f"exit {rc}\nseconds {secs}\nended {now()}\n")
            except OSError as e:
                self.log(f"cannot write {name}.done: {e}")
            del self.running[name]
            self.finished.append((name, rc, secs))
            self.log(f"finished {name}: exit {rc}, {secs} s")

    def heartbeat(self):
        for name in self.running:
            self.copy_out(name)
        du = shutil.disk_usage(self.work)
        lines = [f"time {now()}", f"cores {os.cpu_count()}, slots {self.slots}, load {os.getloadavg()[0]:.2f}",
                 meminfo(), f"local disk {du.free // 2**30} GB free", f"running {len(self.running)}:"]
        lines += [f"  {n} ({int(time.time() - t0)} s)" for n, (_, t0) in sorted(self.running.items())]
        lines += [f"finished {len(self.finished)}:"] + [f"  {n}: exit {rc}, {s} s" for n, rc, s in self.finished[-30:]]
        try:
            open(os.path.join(self.bridge, "status.txt"), "w").write("\n".join(lines) + "\n")
        except OSError as e:
            self.log(f"cannot write status.txt: {e}")

    def shutdown(self, why):
        for name in list(self.running):
            self.stop(name, why)
        time.sleep(2)
        self.reap()
        self.heartbeat()

    def run(self):
        self.log(f"worker up: {self.bridge}, {self.slots} slots, {os.cpu_count()} cores")
        while True:
            if os.path.exists(os.path.join(self.bridge, "STOP")):
                self.shutdown("STOP file")
                self.log("worker stopped (STOP file)")
                return
            self.reap()
            for name in self.pending()[: max(0, self.slots - len(self.running))]:
                self.start(name)
            if time.time() - self.last_copy >= COPY_EVERY:
                self.heartbeat()
                self.last_copy = time.time()
            time.sleep(POLL_EVERY)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bridge")
    ap.add_argument("--slots", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--work", default="/content/work")
    a = ap.parse_args()
    w = Worker(os.path.abspath(a.bridge), a.slots, os.path.abspath(a.work))
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    try:
        w.run()
    except (KeyboardInterrupt, SystemExit):
        w.shutdown("worker interrupted")
        w.log("worker stopped (interrupted)")


if __name__ == "__main__":
    main()
