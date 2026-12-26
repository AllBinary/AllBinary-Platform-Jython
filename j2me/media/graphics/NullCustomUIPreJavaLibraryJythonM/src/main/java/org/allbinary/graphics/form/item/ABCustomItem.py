# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ABCustomItem(object):
    NULL_CUSTOM_ITEM = None
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if ABCustomItem.NULL_CUSTOM_ITEM is NullUtil.getInstance().NULL_OBJECT:
            ABCustomItem.NULL_CUSTOM_ITEM = ABCustomItem(StringUtil.getInstance().EMPTY_STRING, BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)
        return ABCustomItem.NULL_CUSTOM_ITEM
    

    @java_hints(label="str", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, label, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    @java_hints(owner="Screen")
    def setOwner(self, owner):
        from ab.javax.microedition.lcdui.Screen import Screen
        pass
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintUnselected(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def isFocusable(self):
        return False
    

    def getLabel(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(label="str")
    def setLabel(self, label):
        pass
    

    def getHeight(self):
        return 0
    

    @java_hints(height="int")
    def setHeight(self, height):
        pass
    

    def getValue(self):
        return 0.0
    

    @java_hints(value="float")
    def setValue(self, value):
        pass
    

    def getMinimumWidth(self):
        return 0
    

    def getMinimumHeight(self):
        return 0
    

    @java_hints(graphics="Graphics")
    def preMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Screen import Screen
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


def _ABCustomItem_NULL_CUSTOM_ITEM():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(ABCustomItem, "NULL_CUSTOM_ITEM", _ABCustomItem_NULL_CUSTOM_ITEM)

