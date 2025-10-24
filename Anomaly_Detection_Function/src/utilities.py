# src/utilities.py

import numpy as np
import sys
import pkg_resources

def check_python_version(required_version=(3, 10)):
    current_version = sys.version_info[:2]
    if current_version != required_version:
        raise RuntimeError(f"Python {required_version[0]}.{required_version[1]} is required, but you are using Python {current_version[0]}.{current_version[1]}.")

def check_required_libraries(requirements_file='requirements.txt'):
    with open(requirements_file, 'r') as file:
        required_libraries = file.readlines()

    missing_or_incorrect_version = []

    for requirement in required_libraries:
        requirement = requirement.strip()
        if not requirement or requirement.startswith('#'):
            continue  # Skip empty lines and comments
        try:
            pkg_resources.require(requirement)
        except (pkg_resources.DistributionNotFound, pkg_resources.VersionConflict) as e:
            missing_or_incorrect_version.append(str(e))

    if missing_or_incorrect_version:
        raise RuntimeError(f"The following library issues were found:\n" + "\n".join(missing_or_incorrect_version))
    else:
        print("All required libraries with correct versions are installed.")


def moving_average(data, window_size):
    window_size=int(window_size)
    cumsum = np.cumsum(np.insert(data, 0, 0)) 
    return (cumsum[window_size:] - cumsum[:-window_size]) / float(window_size)