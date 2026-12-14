import importlib.util, os, subprocess
from config_local import SQLITE_PATH

# pgAdmin creates its first login from these variables only when it creates its database. Without them it would
# create a login nobody can use, so refuse to start until both are set.
if not os.path.exists(SQLITE_PATH) and not (os.environ.get("PGADMIN_SETUP_EMAIL") and os.environ.get("PGADMIN_SETUP_PASSWORD")):
    print("Set PGADMIN_SETUP_EMAIL and PGADMIN_SETUP_PASSWORD in the app environment variables, then restart.", flush=True)
    raise SystemExit(1)

# Define some constants and paths to use later
CPU_COUNT = os.cpu_count()
# Find pgadmin4 wherever pip installed it (.local with pip --user, site-packages otherwise)
PGADMIN_PATH = importlib.util.find_spec("pgadmin4").submodule_search_locations[0]

# Create private pgadmin folder
# This folder will store database, log, and another things about pgAdmin
if not os.path.isdir("/application/.pgadmin4"):
    os.mkdir("/application/.pgadmin4")

# Copy the configuration file inside pgAdmin path
os.system(f"cp config_local.py {PGADMIN_PATH}/config_local.py")

# Define command to finally run pgadmin
command = [
    # this invocates gunicorn as a python module
    "python", "-m", "gunicorn", 
    # pgadmin by default is open on port 5050, this bind requests on :80 to :5050
    "--bind", "0.0.0.0:80",
    # Setup workers (Dont't change workers this! This should be 1)
    # Changing this may cause problems with CSRF!
    "--workers=1", 
    # Setup threads count
    f'--threads={CPU_COUNT}',
    # tells gunicorn the application it will run
    "pgAdmin4:app"
]

subprocess.run(command, cwd=PGADMIN_PATH, env=os.environ)
