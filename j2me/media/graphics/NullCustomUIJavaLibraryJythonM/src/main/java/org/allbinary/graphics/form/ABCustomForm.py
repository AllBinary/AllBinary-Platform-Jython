# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.graphics.form.CustomScreen import CustomScreen


@java_inherited_overloads
class ABCustomForm(CustomScreen):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self, title, items, backgroundBasicColor, foregroundBasicColor):
        ABCustomForm._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        super(ABCustomForm, self).__init__()
        ABCustomForm._init_fields(self)
    

    def getAllitems(self):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return [None] * (0)
    

    def size(self):
        return 0
    

    def setSelectedIndex(self, index):
        pass
    

    def getSelectedIndex(self):
        return 0
    

    def deleteAll(self):
        pass
    

    def delete(self, itemNum):
        pass
    

    def append(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return -1
    

    def insert(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        pass
    

    def set(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        pass
    

    def get(self, itemNum):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return ABCustomItem.getNullInstance()
    

    def getWidth(self):
        raise RuntimeError()
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getTitle(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


