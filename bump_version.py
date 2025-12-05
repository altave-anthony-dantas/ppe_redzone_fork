import os


def get_version() -> list[int]:
    with open("VERSION", "r") as file:
        version = file.readline().split(".")
    return version


def upgrade_version(version: str) -> str:
    major, minor, patch = [int(value) for value in version]
    
    release_type = os.getenv("RELEASE_TYPE", None)
    
    if release_type is None:
        raise Exception("RELEASE_TYPE not set")
    
    if release_type in ["feature", "enhancement"]:
        minor += 1
        patch = 0
        version = f"{major}.{minor}.{patch}"
        print(f"Upgrading minor version: {version}")
        return version
    
    if release_type in ["bugfix", "small-changes"]:
        patch += 1
        version = f"{major}.{minor}.{patch}"
        print(f"Upgrading patch version: {version}")
        return version
    
    if release_type in ["breaking-change"]:
        major += 1
        minor, patch = 0, 0
        version = f"{major}.{minor}.{patch}"
        print(f"Upgrading major version: {version}")
        return version
    
    raise Exception("Unknown release type. Version not changed.")

def bump_version_on_file(version: str) -> None:
    with open("VERSION", "w") as file:
        file.write(version)
        print("New version bumped.")

if __name__ == "__main__":
    version = get_version()
    new_version = upgrade_version(version)
    bump_version_on_file(new_version)