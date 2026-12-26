# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(title="str", items="list[ABCustomItem]", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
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
    

    @java_hints(index="int")
    def setSelectedIndex(self, index):
        pass
    

    def getSelectedIndex(self):
        return 0
    

    def deleteAll(self):
        pass
    

    @java_hints(itemNum="int")
    def delete(self, itemNum):
        pass
    

    @java_hints(item="ABCustomItem")
    def append(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return -1
    

    @java_hints(itemNum="int", item="ABCustomItem")
    def insert(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        pass
    

    @java_hints(itemNum="int", item="ABCustomItem")
    def set(self, itemNum, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        pass
    

    @java_hints(itemNum="int")
    def get(self, itemNum):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return ABCustomItem.getNullInstance()
    

    def getWidth(self):
        raise RuntimeError()
    

    @java_hints(graphics="Graphics")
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


