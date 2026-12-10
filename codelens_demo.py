import subprocess


def archive(name):
    subprocess.run(f"tar czf {name}.tgz {name}", shell=True)
    return name


def last_item(items):
    return items[len(items)]
