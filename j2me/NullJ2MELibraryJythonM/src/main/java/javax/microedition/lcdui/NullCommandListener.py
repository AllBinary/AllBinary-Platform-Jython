# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package javax.microedition.lcdui

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.lcdui.CommandListener import CommandListener


class NullCommandListener(CommandListener):
    NULL_COMMAND_LISTENER = None
    

    def commandAction(self, c, d):
        pass


def _NullCommandListener_NULL_COMMAND_LISTENER():
    return NullCommandListener()

lazy_static(NullCommandListener, "NULL_COMMAND_LISTENER", _NullCommandListener_NULL_COMMAND_LISTENER)

