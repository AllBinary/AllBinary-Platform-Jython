# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class ABCustomItemInterface(object):
    

    def getMinimumWidth(self):
        raise NotImplementedError()
    

    def getMinimumHeight(self):
        raise NotImplementedError()
    

    def getLabel(self):
        raise NotImplementedError()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise NotImplementedError()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintUnselected(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise NotImplementedError()
# from javax.microedition.lcdui.Graphics import Graphics


