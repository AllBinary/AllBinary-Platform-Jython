# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


@java_inherited_overloads
class ABCustomGaugeItem(ABCustomItem):
    NULL_GAUGE_ITEM = None
    

    def __init__(self, label, maxValue, initialValue, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(ABCustomGaugeItem, self).__init__(label, backgroundBasicColor, foregroundBasicColor)
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.string.StringUtil import StringUtil


def _ABCustomGaugeItem_NULL_GAUGE_ITEM():
    from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return ABCustomGaugeItem(StringUtil.getInstance().EMPTY_STRING, 1, 0, BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)

lazy_static(ABCustomGaugeItem, "NULL_GAUGE_ITEM", _ABCustomGaugeItem_NULL_GAUGE_ITEM)

