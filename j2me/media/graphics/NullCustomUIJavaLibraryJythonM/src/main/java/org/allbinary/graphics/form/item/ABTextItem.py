# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.form.item.CustomCustomItem import CustomCustomItem
from ab.org.allbinary.graphics.form.item.ABCustomItemInterface import ABCustomItemInterface


@java_inherited_overloads
class ABTextItem(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CustomCustomItem, ABCustomItemInterface))
    

    @java_hints(label="str", layout="int", altText="str", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, label, layout, altText, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(ABTextItem, self).__init__(label, backgroundBasicColor, foregroundBasicColor)
    

    @java_hints(keyCode="int")
    def keyPressed(self, keyCode):
        pass
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintUnselected(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getLabelStringComponent(self):
        from ab.org.allbinary.graphics.form.item.ABStringComponent import ABStringComponent
        return ABStringComponent.NULL_STRING_COMPONENT
    

    def getMinimumWidth(self):
        return java_super_call(super(ABTextItem, self), "getMinimumWidth")
    

    def getMinimumHeight(self):
        return java_super_call(super(ABTextItem, self), "getMinimumHeight")
    

    def getLabel(self):
        return java_super_call(super(ABTextItem, self), "getLabel")
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(ABTextItem, self), "paintXY", graphics, x, y)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor


