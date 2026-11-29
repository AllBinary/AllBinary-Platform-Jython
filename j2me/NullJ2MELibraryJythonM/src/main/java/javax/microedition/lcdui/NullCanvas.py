# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package javax.microedition.lcdui

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.lcdui.Canvas import Canvas


@java_inherited_overloads
class NullCanvas(Canvas):
    NULL_CANVAS = None
    

    def __init__(self):
        super(NullCanvas, self).__init__()
    

    def setFullScreenMode(self, mode):
        pass
    

    def sizeChanged(self, w, h):
        pass
    _declared_sizeChanged = sizeChanged
    def sizeChanged(self, *args, **kwargs):
        if len(args) + len(kwargs) == 2 and (kwargs or (True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool))): return NullCanvas._declared_sizeChanged(self, *args, **kwargs)
        return super(NullCanvas, self).sizeChanged(*args, **kwargs)
    

    def getCommandStack(self):
        from ab.java.util.Stack import Stack
        raise RuntimeError()
    

    def isCommand(self, command):
        raise RuntimeError()
    

    def addCommand(self, command):
        pass
    

    def removeCommand(self, command):
        pass
    

    def removeAllCommands(self):
        pass
    

    def setCommandListener(self, l):
        pass
    

    def getCustomCommandListener(self):
        raise RuntimeError()
    

    def isPaused(self):
        raise RuntimeError()
    

    def removePauseCommand(self):
        pass
    

    def pause(self):
        pass
    

    def unPause(self):
        pass
    

    # throws Exception
    def process(self):
        pass
    

    def paint(self, graphics):
        pass
    

    def destroy(self):
        pass
    

    def setPaused(self, isPaused):
        raise RuntimeError()
    

    def pointerDragged(self, x, y):
        pass
    

    def pointerPressed(self, x, y):
        pass
    

    def pointerReleased(self, x, y):
        pass
# from java.util.Stack import Stack


def _NullCanvas_NULL_CANVAS():
    return NullCanvas()

lazy_static(NullCanvas, "NULL_CANVAS", _NullCanvas_NULL_CANVAS)

