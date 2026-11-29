# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ABCustomItem(object):
    NULL_CUSTOM_ITEM = None
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if ABCustomItem.NULL_CUSTOM_ITEM == NullUtil.getInstance().NULL_OBJECT:
            ABCustomItem.NULL_CUSTOM_ITEM = ABCustomItem(StringUtil.getInstance().EMPTY_STRING, BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)
        return ABCustomItem.NULL_CUSTOM_ITEM
    

    def __init__(self, label, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    def setOwner(self, owner):
        from ab.javax.microedition.lcdui.Screen import Screen
        pass
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def paintUnselected(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def isFocusable(self):
        return False
    

    def getLabel(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def setLabel(self, label):
        pass
    

    def getHeight(self):
        return 0
    

    def setHeight(self, height):
        pass
    

    def getValue(self):
        return 0.0
    

    def setValue(self, value):
        pass
    

    def getMinimumWidth(self):
        return 0
    

    def getMinimumHeight(self):
        return 0
    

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

