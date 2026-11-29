# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.form.item.CustomCustomItem import CustomCustomItem
from ab.org.allbinary.graphics.form.item.ABCustomItemInterface import ABCustomItemInterface


@java_inherited_overloads
class ABTextItem(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CustomCustomItem, ABCustomItemInterface))
    

    def __init__(self, label, layout, altText, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(ABTextItem, self).__init__(label, backgroundBasicColor, foregroundBasicColor)
    

    def keyPressed(self, keyCode):
        pass
    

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
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(ABTextItem, self), "paintXY", graphics, x, y)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor


