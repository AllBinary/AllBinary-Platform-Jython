# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class ABCustomItemInterface(object):
    

    def getMinimumWidth(self):
        raise NotImplementedError()
    

    def getMinimumHeight(self):
        raise NotImplementedError()
    

    def getLabel(self):
        raise NotImplementedError()
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise NotImplementedError()
    

    def paintUnselected(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise NotImplementedError()
# from javax.microedition.lcdui.Graphics import Graphics


