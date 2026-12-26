# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ABStringComponent(object):
    NULL_STRING_COMPONENT = None
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        return BasicColorFactory.getInstance().WHITE
    

    @java_hints(backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        return BasicColorFactory.getInstance().WHITE
    

    @java_hints(foregroundBasicColor="BasicColor")
    def setForegroundBasicColor(self, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


def _ABStringComponent_NULL_STRING_COMPONENT():
    from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
    return ABStringComponent(BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)

lazy_static(ABStringComponent, "NULL_STRING_COMPONENT", _ABStringComponent_NULL_STRING_COMPONENT)

