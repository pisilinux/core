#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import shelltools
from pisi.actionsapi import python3modules
from pisi.actionsapi import pisitools
from pisi.actionsapi import get

def build():
    python3modules.compile()
    shelltools.system("./meson.py setup docs docs.build --prefix /usr -D html=false")
    shelltools.system("./meson.py compile -C docs.build")


def install():
    python3modules.install()

    shelltools.system("./meson.py install -C docs.build --destdir '%s'" % get.installDIR())
    
    pisitools.insinto("/usr/share/vim/vimfiles", "data/syntax-highlighting/vim/*")
    pisitools.insinto("/usr/share/zsh/site-functions", "data/shell-completions/zsh/*")
    pisitools.insinto("/usr/share/bash-completion/completions", "data/shell-completions/bash/*")
    pisitools.remove("/usr/share/vim/vimfiles/README")

    pisitools.insinto("/usr/share/doc/meson", "docs.build/reference_manual.json")
    
    pisitools.dodoc("COPYING", "README*")
