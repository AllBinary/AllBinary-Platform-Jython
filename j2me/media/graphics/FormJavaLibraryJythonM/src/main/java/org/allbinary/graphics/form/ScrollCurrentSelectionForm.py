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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.form.ScrollSelectionForm import ScrollSelectionForm


@java_inherited_overloads
class ScrollCurrentSelectionForm(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ScrollSelectionForm, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("moveForSmallScreen", False)
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("processor", None)
        vars(self).setdefault("preItemIndexDx", None)
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)
        vars(self).setdefault("maxWidth", 0)

    def _init_fields(self):
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        if "moveForSmallScreen" not in vars(self): self.moveForSmallScreen = False
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        self.processor = Processor.getInstance()
        self.preItemIndexDx = ItemIndexDx.getInstance()
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
        self.maxWidth = 0
    

    @java_hints(title="str", items="list[ABCustomItem]", formPaintableFactory="ItemPaintableFactory", border="int", adjustedExtraBorder="int", moveForSmallScreen="bool", backgroundBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, title, items, formPaintableFactory, border, adjustedExtraBorder, moveForSmallScreen, backgroundBasicColor, foregroundBasicColor):
        ScrollCurrentSelectionForm._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        super(ScrollCurrentSelectionForm, self).__init__(title, items, formPaintableFactory, border, adjustedExtraBorder, backgroundBasicColor, foregroundBasicColor)
        ScrollCurrentSelectionForm._init_fields(self)
        self.moveForSmallScreen = moveForSmallScreen
    

    # throws Exception
    @java_hints(rectangle="Rectangle", formType="FormType")
    def init(self, rectangle, formType):
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.org.allbinary.graphics.form.VerticalFormProcessor import VerticalFormProcessor
        from ab.org.allbinary.graphics.form.VerticalItemIndexDx import VerticalItemIndexDx
        from ab.org.allbinary.graphics.form.HorizontalFormProcessor import HorizontalFormProcessor
        from ab.org.allbinary.graphics.form.HorizontalItemIndexDx import HorizontalItemIndexDx
        from ab.org.allbinary.graphics.form.TempHorizontalFormProcessor import TempHorizontalFormProcessor
        from ab.org.allbinary.graphics.form.TempHorizontalItemIndexDx import TempHorizontalItemIndexDx
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        java_super_call(super(ScrollCurrentSelectionForm, self), "init", rectangle, formType)
        formTypeFactory = FormTypeFactory.getInstance()
        if formType is formTypeFactory.TEMP_HORIZONTAL_FORM:
            self.processor = TempHorizontalFormProcessor(self)
            self.preItemIndexDx = TempHorizontalItemIndexDx(self)
        elif formType is formTypeFactory.HORIZONTAL_FORM:
            self.processor = HorizontalFormProcessor(self)
            self.preItemIndexDx = HorizontalItemIndexDx(self)
        elif formType is formTypeFactory.VERTICAL_CENTER_FORM:
            self.processor = VerticalFormProcessor(self)
            self.preItemIndexDx = VerticalItemIndexDx(self)
        elif formType is formTypeFactory.NULL_FORM_TYPE:
            pass
        else:
            self.logUtil.putF(formTypeFactory.UNK, self, self.commonStrings.INIT)
        self.myFontProcessor = self.updateMyFontProcessor
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def processTempHorizontalForm(self):
        self.dx = (_jw if [_jw for _jw in (self.x - 30,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) + (self.rectangle.getWidth() >> 1)
        self.dy = self.y
    

    def processHorizontalForm(self):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        size = self.size()
        totalWidth = 0
        item = None
        for index in range(0, size):
            item = self.get(index)
            totalWidth += item.getMinimumWidth() + self.border
        self.dx = self.x + (self.rectangle.getWidth() >> 1) - (int(totalWidth) >> (int(1) & 31))
        self.dy = self.y + (self.rectangle.getHeight() >> 1)
        if self.moveForSmallScreen:
            maxTitleHeight = 175
            if self.dy < maxTitleHeight:
                self.dy = maxTitleHeight
    

    def processVerticalForm(self):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        totalHeight = 0
        size = self.size()
        item2 = None
        for index in range(0, size):
            item2 = self.get(index)
            if self.maxWidth < item2.getMinimumWidth():
                self.maxWidth = item2.getMinimumWidth()
            totalHeight += item2.getMinimumHeight() + self.border
        self.dx = (java_divide((self.rectangle.getWidth() - self.maxWidth), 2))
        if self.size() > 0:
            self.dy = self.y + (java_divide((self.rectangle.getHeight() - totalHeight), 2))
            if self.moveForSmallScreen:
                maxTitleHeight = 175
                if self.dy < maxTitleHeight:
                    self.dy = maxTitleHeight
        else:
            self.dy = self.y
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getXTempHorizontalForm(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return self.getDiffX(item)
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getXHorizontalForm(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return 0
    

    @java_hints(index="int", item="ABCustomItem", dx="int", dy="int")
    def getXVerticalForm(self, index, item, dx, dy):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return (_jw if [_jw for _jw in (self.getDiffX(item) + self.halfBorder,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(item="ABCustomItem")
    def getDiffX(self, item):
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return ((self.maxWidth - item.getMinimumWidth()) >> 1)
    

    def getDx(self):
        return self.dx
    

    def getDy(self):
        return self.dy
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.org.allbinary.graphics.form.FormTypeFactory import FormTypeFactory
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        try:
            self.processor.process()
            delta = 0
            deltaX = self.getDx()
            deltaY = self.getDy()
            size = self.size()
            formTypeFactory = FormTypeFactory.getInstance()
            item = None
            for index in range(0, size):
                item = self.get(index)
                diffX = self.preItemIndexDx.getDx(index, item, self.dx, self.dy)
                if index == self.getSelectedIndex():
                    delta = self.paintItem(graphics, index, item, (_jw if [_jw for _jw in (deltaX + diffX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), deltaY)
                    self.paintable.paint(graphics, index, (_jw if [_jw for _jw in (deltaX + diffX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), deltaY)
                else:
                    delta = self.paintUnselectedItem(graphics, index, item, (_jw if [_jw for _jw in (deltaX + diffX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), deltaY)
                    self.paintable.paint(graphics, index, (_jw if [_jw for _jw in (deltaX + diffX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), deltaY)
                if self.formType is formTypeFactory.TEMP_HORIZONTAL_FORM:
                    pass
                elif self.formType is formTypeFactory.HORIZONTAL_FORM:
                    deltaX = delta
                elif self.formType is formTypeFactory.VERTICAL_CENTER_FORM:
                    deltaY = delta
                else:
                    raise Exception(formTypeFactory.UNK)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.canvasStrings.PAINT, e)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
from ab.org.allbinary.graphics.form.ItemIndexDx import ItemIndexDx


