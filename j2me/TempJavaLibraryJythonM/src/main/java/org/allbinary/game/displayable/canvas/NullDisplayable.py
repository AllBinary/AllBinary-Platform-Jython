# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.javax.microedition.lcdui.Canvas import Canvas


#Temp should not be in any build
@java_inherited_overloads
class NullDisplayable(Canvas):
    SINGLETON = None
    

    @staticmethod
    def getInstance():
        return NullDisplayable.SINGLETON
    

    def __init__(self):
        super(NullDisplayable, self).__init__()
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics


def _NullDisplayable_SINGLETON():
    return NullDisplayable()

lazy_static(NullDisplayable, "SINGLETON", _NullDisplayable_SINGLETON)

