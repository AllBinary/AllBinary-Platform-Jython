# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.form.PaintableForm import PaintableForm


@java_inherited_overloads
class ScrollSelectionForm(PaintableForm):
    NULL_SCROLL_SELECTION_FORM = None
    NULL_SCROLL_SELECTION_HORIZONTAL_FORM = None
    INSIDE_FORM = " inside form"
    IS_IN_FORM = "isInForm"
    GET_SELECTED_INDEX = "getSelectedIndexForPoint"
    def _java_defaults(self):
        vars(self).setdefault("rectangleCollisionUtil", None)
        vars(self).setdefault("border", 0)
        vars(self).setdefault("halfBorder", 0)
        vars(self).setdefault("buttonBasicColor", None)
        vars(self).setdefault("scrollSelectionFormFormTypeItemIndexPaintable", None)
        vars(self).setdefault("formTypeItemIndexDx", None)
        vars(self).setdefault("paintable", None)
        vars(self).setdefault("adjustedExtraBorder", 0)

    def _init_fields(self):
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        self.rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        if "border" not in vars(self): self.border = 0
        if "halfBorder" not in vars(self): self.halfBorder = 0
        if "buttonBasicColor" not in vars(self): self.buttonBasicColor = None
        self.scrollSelectionFormFormTypeItemIndexPaintable = ItemIndexPaintable.getInstance()
        self.formTypeItemIndexDx = ItemIndexDx.getInstance()
        self.paintable = ItemPaintableFactory.getInstance()
        if "adjustedExtraBorder" not in vars(self): self.adjustedExtraBorder = 0
    

    @staticmethod
    @java_hints(title="str", items="list[ABCustomItem]", formPaintableFactory="ItemPaintableFactory", border="int", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def createForm(title, items, formPaintableFactory, border, backgroundBasicColor, foregroundBasicColor):
        from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory
        from ab.org.allbinary.graphics.form.PaintableForm import PaintableForm
        from ab.org.allbinary.graphics.form.PaintableForm import PaintableForm
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            if formPaintableFactory is ItemPaintableFactory.getInstance():
                return ScrollSelectionForm(title, items, formPaintableFactory, border, -3, backgroundBasicColor, foregroundBasicColor)
            else:
                commonStrings = CommonStrings.getInstance()
                logUtil = LogUtil.getInstance()
                logUtil.putF(commonStrings.EXCEPTION, logUtil, commonStrings.EXCEPTION)
                return PaintableForm.getNullPaintableForm()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            logUtil = LogUtil.getInstance()
            logUtil.put(commonStrings.EXCEPTION, logUtil, commonStrings.EXCEPTION, e)
            return PaintableForm.getNullPaintableForm()
    

    @staticmethod
    def getNullScrollSelectionForm():
        from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if ScrollSelectionForm.NULL_SCROLL_SELECTION_FORM is NullUtil.getInstance().NULL_OBJECT:
            ScrollSelectionForm.NULL_SCROLL_SELECTION_FORM = ScrollSelectionForm.createForm(StringUtil.getInstance().EMPTY_STRING, [None] * (0), ItemPaintableFactory.getInstance(), 0, BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)
        return ScrollSelectionForm.NULL_SCROLL_SELECTION_FORM
    

    @staticmethod
    def getNullScrollSelectionFormHorizontal():
        from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if ScrollSelectionForm.NULL_SCROLL_SELECTION_HORIZONTAL_FORM is NullUtil.getInstance().NULL_OBJECT:
            ScrollSelectionForm.NULL_SCROLL_SELECTION_HORIZONTAL_FORM = ScrollSelectionForm.createForm(StringUtil.getInstance().EMPTY_STRING, [None] * (0), ItemPaintableFactory.getInstance(), 0, BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)
        return ScrollSelectionForm.NULL_SCROLL_SELECTION_HORIZONTAL_FORM
    

    @java_hints(title="str", items="list[ABCustomItem]", formPaintableFactory="ItemPaintableFactory", border="int", adjustedExtraBorder="int", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, title, items, formPaintableFactory, border, adjustedExtraBorder, backgroundBasicColor, foregroundBasicColor):
        ScrollSelectionForm._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        super(ScrollSelectionForm, self).__init__(title, items, backgroundBasicColor, foregroundBasicColor)
        ScrollSelectionForm._init_fields(self)
        self.adjustedExtraBorder = adjustedExtraBorder
        self.buttonBasicColor = foregroundBasicColor
        self.border = border
        self.halfBorder = (int(border) >> (int(1) & 31))
        self.paintable = formPaintableFactory.getInstanceItemPaintable(self)
    

    # throws Exception
    @java_hints(rectangle="Rectangle", formType="FormType")
    def init(self, rectangle, formType):
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.ScrollSelectionFormTempHorizontalPaintable import ScrollSelectionFormTempHorizontalPaintable
        from ab.org.allbinary.graphics.form.ScrollSelectionFormTempHorizontalDx import ScrollSelectionFormTempHorizontalDx
        from ab.org.allbinary.graphics.form.ScrollSelectionFormVerticalPaintable import ScrollSelectionFormVerticalPaintable
        from ab.org.allbinary.graphics.form.ScrollSelectionFormVericalDx import ScrollSelectionFormVericalDx
        from ab.org.allbinary.graphics.form.ScrollSelectionFormHorizontalPaintable import ScrollSelectionFormHorizontalPaintable
        from ab.org.allbinary.graphics.form.ScrollSelectionFormHorizontalDx import ScrollSelectionFormHorizontalDx
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        java_super_call(super(ScrollSelectionForm, self), "init", rectangle, formType)
        formTypeFactory = FormTypeFactory.getInstance()
        if formType is formTypeFactory.HORIZONTAL_FORM:
            self.scrollSelectionFormFormTypeItemIndexPaintable = ScrollSelectionFormHorizontalPaintable(self)
            self.formTypeItemIndexDx = ScrollSelectionFormHorizontalDx(self)
        elif formType is formTypeFactory.VERTICAL_CENTER_FORM:
            self.scrollSelectionFormFormTypeItemIndexPaintable = ScrollSelectionFormVerticalPaintable(self)
            self.formTypeItemIndexDx = ScrollSelectionFormVericalDx(self)
        elif formType is formTypeFactory.TEMP_HORIZONTAL_FORM:
            self.scrollSelectionFormFormTypeItemIndexPaintable = ScrollSelectionFormTempHorizontalPaintable(self)
            self.formTypeItemIndexDx = ScrollSelectionFormTempHorizontalDx(self)
        elif formType is formTypeFactory.NULL_FORM_TYPE:
            pass
        else:
            raise Exception(formTypeFactory.UNK)
    

    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int")
    def paintItemHorizontal(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        width = item.getMinimumWidth()
        return (_jw if [_jw for _jw in (x + width + self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int")
    def paintItemVertical(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        height = item.getMinimumHeight()
        return (_jw if [_jw for _jw in (y + height + self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int")
    def paintItemTempHorizontal(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return 0
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getSelectedIndexForPointHorizontalDx(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return (_jw if [_jw for _jw in (dx - self.halfBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getSelectedIndexForPointVerticalDx(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return (_jw if [_jw for _jw in (dx + self.getDiffX(item),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getSelectedIndexForPointTempHorizontalDx(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return (_jw if [_jw for _jw in (dx + self.getDiffX(item),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(item="ABCustomItem")
    def append(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return java_super_call(super(ScrollSelectionForm, self), "append", item)
    

    # throws Exception
    @java_hints(point="GPoint")
    def getSelectedItem(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        index = self.getSelectedIndexForPoint(point)
        if index != -1:
            return self.get(index)
        else:
            return ABCustomItem.getNullInstance()
    

    # throws Exception
    @java_hints(item="ABCustomItem")
    def getItemIndex(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        nextItem = None
        size = self.size()
        for index in range(0, size):
            nextItem = self.get(index)
            if nextItem is item:
                return index
        return -1
    

    def getStartIndex(self):
        return 0
    

    # throws Exception
    @java_hints(point="GPoint")
    def getSelectedIndexForPoint(self, point):
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        start = self.getStartIndex()
        size = self.size()
        dx = self.getDx()
        dy = self.getDy()
        formTypeFactory = FormTypeFactory.getInstance()
        commonLabels = CommonLabels.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(commonLabels.START_LABEL)
        stringBuffer.appendint(start)
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(commonLabels.TOTAL_LABEL)
        stringBuffer.appendint(size)
        self.logUtil.putF(unicode(stringBuffer), self, ScrollSelectionForm.GET_SELECTED_INDEX)
        item = None
        width = 0
        height = 0
        diffX = 0
        for index in range(start, size):
            item = self.get(index)
            width = item.getMinimumWidth()
            height = item.getMinimumHeight()
            diffX = self.formTypeItemIndexDx.getDx(index, item, dx, dy)
            if self.rectangleCollisionUtil.isInside(diffX, (_jw if [_jw for _jw in (dy - self.halfBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (diffX + width + self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (dy + height + self.halfBorder + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), point.getX(), point.getY()):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(commonLabels.ITEM_LABEL)
                stringBuffer.append(item.getLabel())
                stringBuffer.append(CommonSeps.getInstance().SPACE)
                stringBuffer.append(commonLabels.INDEX_LABEL)
                stringBuffer.appendint(index)
                self.logUtil.putF(unicode(stringBuffer), self, ScrollSelectionForm.GET_SELECTED_INDEX)
                return index
            if self.formType is formTypeFactory.HORIZONTAL_FORM:
                dx = (_jw if [_jw for _jw in (dx + width + self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                if dx > self.rectangle.getMaxX():
                    break
            elif self.formType is formTypeFactory.VERTICAL_CENTER_FORM:
                dy = (_jw if [_jw for _jw in (dy + height + self.border,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                if dy > self.rectangle.getMaxY():
                    break
            elif self.formType is formTypeFactory.NULL_FORM_TYPE:
                pass
            else:
                raise Exception(formTypeFactory.UNK)
        return -1
    

    # throws Exception
    @java_hints(gameKeyCode="int")
    def processInputKey(self, gameKeyCode):
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.javax.microedition.lcdui.Canvas import Canvas
        formTypeFactory = FormTypeFactory.getInstance()
        if self.size() == 0:
            return -1
        index = self.getSelectedIndex()
        if self.formType is formTypeFactory.HORIZONTAL_FORM or self.formType is formTypeFactory.TEMP_HORIZONTAL_FORM:
            if gameKeyCode == Canvas.RIGHT:
                index = index + 1 if index != 2147483647 else -2147483648
            elif gameKeyCode == Canvas.LEFT:
                index = index - 1 if index != -2147483648 else 2147483647
        elif self.formType is formTypeFactory.VERTICAL_CENTER_FORM:
            if gameKeyCode == Canvas.DOWN:
                index = index + 1 if index != 2147483647 else -2147483648
            elif gameKeyCode == Canvas.UP:
                index = index - 1 if index != -2147483648 else 2147483647
        elif self.formType is formTypeFactory.NULL_FORM_TYPE:
            pass
        else:
            raise Exception(formTypeFactory.UNK)
        max = (_jw if [_jw for _jw in (self.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if index < 0:
            self.setSelectedIndex(0)
        elif index > max:
            self.setSelectedIndex(max)
        else:
            self.setSelectedIndex(index)
        return -1
    

    @java_hints(point="GPoint")
    def isInForm(self, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if self.rectangleCollisionUtil.isInside(self.x, (_jw if [_jw for _jw in (self.y - self.halfBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.rectangle.getMaxX() + self.border, self.rectangle.getMaxY() + self.border, point.getX(), point.getY()):
            self.logUtil.putF(unicode(StringMaker().append(StringUtil.getInstance().toString(point)).append(ScrollSelectionForm.INSIDE_FORM)), self, ScrollSelectionForm.IS_IN_FORM)
            return True
        return False
    

    # throws Exception
    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int")
    def paintItem(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        item.paintXY(graphics, x, y)
        width = item.getMinimumWidth()
        height = item.getMinimumHeight()
        graphics.setColor(int(self.getButtonBasicColor()))
        adjustedBorder = 3
        graphics.drawRect((_jw if [_jw for _jw in (x - self.halfBorder - adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y - self.halfBorder - adjustedBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (width + self.border + self.adjustedExtraBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (height + self.border + self.adjustedExtraBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        return self.scrollSelectionFormFormTypeItemIndexPaintable.paint(graphics, index, item, x, y)
    

    # throws Exception
    @java_hints(graphics="Graphics", index="int", item="ABCustomItem", x="int", y="int")
    def paintUnselectedItem(self, graphics, index, item, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        graphics.setColor(int(self.getButtonBasicColor()))
        item.paintUnselected(graphics, x, y)
        return self.scrollSelectionFormFormTypeItemIndexPaintable.paint(graphics, index, item, x, y)
    

    @java_hints(item="ABCustomItem")
    def getDiffX(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return 0
    

    def getDx(self):
        return self.x
    

    def getDy(self):
        return self.y
    

    @java_hints(buttonBasicColor="BasicColor")
    def setButtonBasicColor(self, buttonBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.buttonBasicColor = buttonBasicColor
    

    def getButtonBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.buttonBasicColor
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.graphics.form.ItemPaintableFactory import ItemPaintableFactory
from ab.org.allbinary.graphics.form.ItemIndexPaintable import ItemIndexPaintable
from ab.org.allbinary.graphics.form.ItemIndexDx import ItemIndexDx


def _ScrollSelectionForm_NULL_SCROLL_SELECTION_FORM():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(ScrollSelectionForm, "NULL_SCROLL_SELECTION_FORM", _ScrollSelectionForm_NULL_SCROLL_SELECTION_FORM)

def _ScrollSelectionForm_NULL_SCROLL_SELECTION_HORIZONTAL_FORM():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(ScrollSelectionForm, "NULL_SCROLL_SELECTION_HORIZONTAL_FORM", _ScrollSelectionForm_NULL_SCROLL_SELECTION_HORIZONTAL_FORM)

