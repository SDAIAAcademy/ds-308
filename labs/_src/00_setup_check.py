# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Setup check
#
# Run this once before Day 1, locally or in Colab. It imports what the labs use, reads the case data, draws one
# chart and asks the AI tutor one question. It prints what is missing; nothing here is an exercise.

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-308.git"
    if not Path("/content/data-storytelling").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/data-storytelling"], check=True)
    os.chdir("/content/data-storytelling/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("nakhla.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

# %%
missing = []
for name in ("numpy", "pandas", "altair"):
    try:
        mod = __import__(name)
        print(f"{name:8} {mod.__version__}")
    except ImportError:
        missing.append(name)
print("missing:", ", ".join(missing) if missing else "nothing")

# %%
import nakhla as U

pilot = U.csv("pilot")
base = U.csv("appointments_2025")
print(f"{len(base):,} appointments in 2025, {len(pilot):,} in the pilot, {len(U.findings())} findings, "
      f"{len(U.ledger())} numbers in the ledger")
U.check(len(base) == 30_000 and len(pilot) == 5_012, "the case data is in place")

# %%
U.exploratory("lead")

# %%
key = "set" if os.getenv("OPENROUTER_API_KEY") else "not set: the labs will use the stand-in tutor"
print("OPENROUTER_API_KEY:", key)
print(U.tutor("Send a reminder before every appointment.", "Is the answer first?"))
