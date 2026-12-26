# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class EmulatorViewInterface(object):
    

    @java_hints(midlet="MIDlet")
    def setMidlet(self, midlet):
        from ab.javax.microedition.midlet.MIDlet import MIDlet
        raise NotImplementedError()
    

    @java_hints(midletActivity="object")
    def onEmulatorInitComplete(self, midletActivity):
        raise NotImplementedError()
    

    @java_hints(displayable="Displayable")
    def onSetDisplayable(self, displayable):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        raise NotImplementedError()
# from javax.microedition.lcdui.Displayable import Displayable
# from javax.microedition.midlet.MIDlet import MIDlet


