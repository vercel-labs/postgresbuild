from __future__ import annotations

import shlex
from typing import TYPE_CHECKING, ClassVar

from ggbuild.updater import UpdateableBundledCAutoconfPackage, UpdatePolicy

if TYPE_CHECKING:
    from ggbuild import packages, targets
    from ggbuild.packages import sources as package_sources


class Gettext(UpdateableBundledCAutoconfPackage):
    title, ident = "GNU gettext", "gettext"
    aliases: ClassVar[list[str]] = ["gettext-dev"]
    sources: ClassVar[list[str | package_sources.SourceDecl]] = [
        {
            "url": "https://ftp.gnu.org/gnu/gettext/gettext-{version}.tar.xz",
            "mirrors": [
                "https://ftpmirror.gnu.org/gettext/gettext-{version}.tar.xz"
            ],
        }
    ]
    update_policy: ClassVar[UpdatePolicy] = {
        "type": "html-index",
        "url": "https://ftp.gnu.org/gnu/gettext/",
        "pattern": r"gettext-(\d+\.\d+(?:\.\d+)?)\.tar\.xz",
    }

    def sh_get_configure_command(self, build: targets.Build) -> str:
        source = build.get_source_dir(self, relative_to="pkgbuild")
        return shlex.quote(str(source / "gettext-runtime" / "configure"))

    def get_configure_args(
        self, build: targets.Build, wd: str | None = None
    ) -> packages.Args:
        return super().get_configure_args(build, wd) | {
            "--disable-csharp": None,
            "--disable-java": None,
            "--disable-libasprintf": None,
            "--disable-openmp": None,
            "--with-included-libintl": None,
            "--without-emacs": None,
            "--without-git": None,
        }

    def get_shlibs(self, build: targets.Build) -> list[str]:
        return ["intl"]


Gettext(
    "1.0",
    sha256="71132a3fb71e68245b8f2ac4e9e97137d3e5c02f415636eb508ae607bc01add7",
)
