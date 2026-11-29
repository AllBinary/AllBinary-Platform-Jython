# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class EmulatorViewInterface(object):
    

    def setMidlet(self, midlet):
        from ab.javax.microedition.midlet.MIDlet import MIDlet
        raise NotImplementedError()
    

    def onEmulatorInitComplete(self, midletActivity):
        raise NotImplementedError()
    

    def onSetDisplayable(self, displayable):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        raise NotImplementedError()
# from javax.microedition.lcdui.Displayable import Displayable
# from javax.microedition.midlet.MIDlet import MIDlet


