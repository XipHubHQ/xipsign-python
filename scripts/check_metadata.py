"""
Reads the metadata of the wheel and the source archive `uv build` made, as the lessons for a
package's publish ask before the first one and again in the registry after: the package is XipSign's
alone, its links are the repository's and the site's Contact page, it names no address to write to,
and it holds the code and nothing else. Run it with the folder they were built into.
"""

import sys
import tarfile
import zipfile
from email.message import Message
from email.parser import Parser
from pathlib import Path

NAME = "xipsign-sdk"
PROJECT_URLS = {
    "Homepage, https://github.com/XipHubHQ/xipsign-python#readme",
    "Repository, https://github.com/XipHubHQ/xipsign-python",
    "Issues, https://xipsign.com/contact",
}
LICENSE_FILES = {"LICENSE", "THIRD-PARTY-NOTICES.md"}
SOURCE = "xipsign"
"""The one folder of code each archive holds; the wheel's other folder is its own metadata."""


def breaks(headers: Message, where: str) -> list[str]:
    """What the headers, as `where` holds them, get wrong."""
    found: list[str] = []
    if headers.get("Name") != NAME:
        found.append(f"{where}: Name is {headers.get('Name')!r}, not {NAME!r}")
    if headers.get("License-Expression") != "MIT":
        found.append(f"{where}: License-Expression is not MIT")
    if headers.get("Requires-Python") != ">=3.11":
        found.append(f"{where}: Requires-Python is not >=3.11")
    if set(headers.get_all("Project-URL", [])) != PROJECT_URLS:
        found.append(f"{where}: Project-URL is not the repository, its readme and the Contact page")
    if set(headers.get_all("License-File", [])) != LICENSE_FILES:
        found.append(f"{where}: License-File is not {sorted(LICENSE_FILES)}")
    for name in ("Author-email", "Maintainer", "Maintainer-email"):
        if headers.get(name) is not None:
            found.append(f"{where}: {name} is set, and the package names no one to write to")
    if any("@" in value for _, value in headers.items()):
        found.append(f"{where}: a header holds an address")
    return found


def wheel_breaks(path: Path) -> list[str]:
    """What a wheel gets wrong: its metadata, and any file outside the code and its metadata."""
    with zipfile.ZipFile(path) as wheel:
        names = wheel.namelist()
        metadata = [name for name in names if name.endswith(".dist-info/METADATA")]
        if len(metadata) != 1:
            return [f"{path.name}: it holds {len(metadata)} METADATA files, not one"]
        found = breaks(
            Parser().parsestr(wheel.read(metadata[0]).decode("utf-8"), headersonly=True), path.name
        )
    dist_info = metadata[0].split("/")[0]
    for name in names:
        if name.split("/")[0] not in (SOURCE, dist_info):
            found.append(f"{path.name}: {name} is neither the code nor its metadata")
    for required in (f"{SOURCE}/__init__.py", f"{SOURCE}/py.typed"):
        if required not in names:
            found.append(f"{path.name}: {required} is missing")
    return found


def source_breaks(path: Path) -> list[str]:
    """What a source archive gets wrong: its metadata."""
    with tarfile.open(path) as archive:
        info = [
            name
            for name in archive.getnames()
            if name.count("/") == 1 and name.endswith("/PKG-INFO")
        ]
        if len(info) != 1:
            return [f"{path.name}: it holds {len(info)} PKG-INFO files, not one"]
        member = archive.extractfile(info[0])
        if member is None:
            return [f"{path.name}: {info[0]} is no file"]
        text = member.read().decode("utf-8")
    return breaks(Parser().parsestr(text, headersonly=True), path.name)


def main(folder: Path) -> int:
    wheels = sorted(folder.glob("*.whl"))
    sources = sorted(folder.glob("*.tar.gz"))
    if len(wheels) != 1 or len(sources) != 1:
        print(f"{folder} holds {len(wheels)} wheels and {len(sources)} sources, not one each")
        return 1
    found = wheel_breaks(wheels[0]) + source_breaks(sources[0])
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
